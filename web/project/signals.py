from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Project, ProjectState
from utils.elasticsearch import client


@receiver(pre_save, sender=Project)
def handle_project_state_change(sender, instance, **kwargs):
    """
    Handle project state changes and trigger elasticsearch reindex when published
    """
    try:
        # Get the project before save to compare states
        if instance.pk:
            old_instance = Project.objects.get(pk=instance.pk)
            old_state = old_instance.state
            new_state = instance.state

            # If state changed to published
            if (
                old_state != ProjectState.PUBLISHED.value
                and new_state == ProjectState.PUBLISHED.value
            ):
                # Prepare the document
                doc = instance.to_elasticsearch_dict()

                # Index the document
                client.index(
                    index="opportunities", id=instance.pk, body=doc, refresh=True
                )
    except Project.DoesNotExist:
        pass  # New project being created
    except Exception as e:
        # Log the error but don't prevent save
        import logging

        logger = logging.getLogger(__name__)
        logger.error(f"Error reindexing project {instance.pk}: {str(e)}")
