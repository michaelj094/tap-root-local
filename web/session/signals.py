from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Session, SessionState
from utils.elasticsearch import client


@receiver(pre_save, sender=Session)
def handle_session_state_change(sender, instance, **kwargs):
    """
    Handle session state changes and trigger elasticsearch reindex when published
    """
    try:
        # Get the session before save to compare states
        if instance.pk:
            old_instance = Session.objects.get(pk=instance.pk)
            old_state = old_instance.state
            new_state = instance.state

            # If state changed to published
            if (
                old_state != SessionState.PUBLISHED.value
                and new_state == SessionState.PUBLISHED.value
            ):
                # Prepare the document
                doc = instance.to_elasticsearch_dict()

                # Index the document
                client.index(
                    index="opportunities", id=instance.pk, body=doc, refresh=True
                )
    except Session.DoesNotExist:
        pass  # New session being created
    except Exception as e:
        # Log the error but don't prevent save
        import logging

        logger = logging.getLogger(__name__)
        logger.error(f"Error reindexing session {instance.pk}: {str(e)}")
