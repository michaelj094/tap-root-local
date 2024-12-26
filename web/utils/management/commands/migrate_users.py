from django.core.management.base import BaseCommand
from django.db import transaction
from django.contrib.auth import get_user_model
from user_profile.models import UserProfile
from registration.models import LegacyRailsIdentity
from django.db.models.signals import post_save
from user_profile.signals import create_or_update_user_profile
from user_profile.models import UserRole


CustomUser = get_user_model()


class Command(BaseCommand):
    help = "Migrates legacy Rails users to new Django auth system"

    def add_arguments(self, parser):
        parser.add_argument(
            "--batch-size",
            type=int,
            default=100,
            help="Number of users to process in each batch",
        )

    def handle(self, *args, **options):
        post_save.disconnect(create_or_update_user_profile, sender=CustomUser)

        try:
            batch_size = options["batch_size"]
            processed_ids = set()

            while True:
                # Get next batch of unprocessed profiles
                batch = (
                    UserProfile.objects.filter(user__isnull=True)
                    .exclude(id__in=processed_ids)
                    .order_by("id")[:batch_size]
                )

                # Convert to list to materialize the query
                batch = list(batch)

                # If no more records to process, we're done
                if not batch:
                    break

                self.stdout.write(f"Processing batch of {len(batch)} profiles")

                for profile in batch:
                    try:
                        with transaction.atomic():
                            password_hash = None

                            try:
                                identity = LegacyRailsIdentity.objects.get(
                                    user_id=profile.id
                                )

                                # Convert Rails BCrypt hash to Django format
                                password_hash = identity.password_digest
                                if password_hash.startswith("$2a$"):
                                    # Replace $2a$ with $2b$ as Django uses the newer format
                                    password_hash = "$2b$" + password_hash[4:]
                                    # Add Django's bcrypt prefix
                                    password_hash = "bcrypt$" + password_hash
                            except LegacyRailsIdentity.DoesNotExist:
                                self.stdout.write(
                                    self.style.WARNING(
                                        f"No identity found for profile {profile.id}"
                                    )
                                )

                            defaults = {
                                "email": profile.email,
                                "is_active": (
                                    not profile.deactivated
                                    if profile.deactivated is not None
                                    else True
                                ),
                                "email_verified": profile.email_confirmed_at
                                is not None,
                            }

                            if password_hash:
                                defaults["password"] = password_hash

                            custom_user, created = CustomUser.objects.get_or_create(
                                id=profile.id, defaults=defaults
                            )

                            if created:
                                if password_hash is None:
                                    custom_user.set_unusable_password()

                                self.stdout.write(
                                    f"Created user {custom_user.id} for profile {profile.id}"
                                )

                                if profile.business:
                                    profile.user_role = UserRole.SMALL_BUSINESS.value
                                elif profile.nonprofit:
                                    profile.user_role = UserRole.NON_PROFIT.value
                                else:
                                    profile.user_role = UserRole.VOLUNTEER.value

                                profile.user = custom_user
                                profile.save()

                    finally:
                        # Track that we've processed this ID regardless of success/failure
                        processed_ids.add(profile.id)

            # Add final diagnostics
            self.stdout.write("\nProcessing Complete")
            self.stdout.write(f"Total profiles processed: {len(processed_ids)}")
            self.stdout.write(
                f"Profiles still without users: {UserProfile.objects.filter(user__isnull=True).count()}"
            )

        finally:
            post_save.connect(create_or_update_user_profile, sender=CustomUser)
