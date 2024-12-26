from utils.elasticsearch import client
from django.core.management.base import BaseCommand
from project.models import Project, ProjectState
from session.models import Session, SessionState
from elasticsearch.helpers import bulk
from datetime import datetime
import elasticsearch

class Command(BaseCommand):
    help = "Create the index and insert Project and Opportunity types"

    def handle(self, *args, **kwargs):
        mapping = {
            "mappings": {
                "properties": {
                    "id": {"type": "integer"},
                    "type": {"type": "keyword"},
                    "name": {"type": "text"},
                    "title": {"type": "text"},
                    "description": {"type": "text"},
                    "short_description": {"type": "text"},
                    "needs": {"type": "text"},
                    "skill": {"type": "keyword"},
                    "organization_id": {"type": "integer"},
                    "organization_website": {"type": "keyword"},
                    "organization_mission": {"type": "text"},
                    "organization_coordinates": {"type": "geo_point"},
                    "project_count": {"type": "integer"},
                    "image_id": {"type": "integer"},
                    "organization_name": {"type": "text"},
                    "organization_location": {"type": "text"},
                    "created_at": {"type": "date"},
                    "cause_root_id": {"type": "keyword"},
                    "cause_root_name": {"type": "text"},
                    "cause_name": {"type": "text"},
                    "category": {"type": "text"},
                    "category_slug": {"type": "keyword"},
                    "category_group_slug": {"type": "keyword"},
                    "image": {"type": "object"},
                    "state": {"type": "keyword"},
                    "is_business": {"type": "boolean"},
                    "favorited_by": {"type": "keyword"},
                    "organization_bytescale_id": {"type": "keyword"}
                }
            }
        }

        # Create new index with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        new_index = f"opportunities_{timestamp}"
        
        # Create the new index
        client.indices.create(index=new_index, body=mapping)

        projects = Project.objects.filter(state=ProjectState.PUBLISHED.value)
        sessions = Session.objects.filter(state=SessionState.PUBLISHED.value)

        def generate_actions():
            for project in projects:
                yield {
                    "_index": new_index,
                    "_source": project.to_elasticsearch_dict()
                }

            for session in sessions:
                yield {
                    "_index": new_index,
                    "_source": session.to_elasticsearch_dict()
                }
            
        success, _ = bulk(client, generate_actions())
        
        # Update alias to point to new index
        alias_name = "opportunities"
        actions = []
        
        try:
            # Check if there's an index with the same name as our desired alias
            if client.indices.exists(index=alias_name):
                # Make the index read-only before cloning
                client.indices.put_settings(
                    index=alias_name,
                    body={"settings": {"index.blocks.write": True}}
                )
                
                # Rename the existing index with a timestamp
                old_index_timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_old')
                old_index_name = f"opportunities_{old_index_timestamp}"
                
                try:
                    client.indices.clone(index=alias_name, target=old_index_name)
                    client.indices.delete(index=alias_name)
                finally:
                    # Make sure to remove the read-only block if something goes wrong
                    client.indices.put_settings(
                        index=old_index_name,
                        body={"settings": {"index.blocks.write": False}}
                    )
                actions.append({"add": {"index": old_index_name, "alias": alias_name}})

            # Get existing indices using the opportunities alias
            existing_indices = client.indices.get_alias(name=alias_name)
            
            # Remove alias from old indices
            for old_index in existing_indices:
                actions.append({"remove": {"index": old_index, "alias": alias_name}})
        except elasticsearch.NotFoundError:
            # Alias doesn't exist yet, that's okay
            pass
            
        # Add alias to new index
        actions.append({"add": {"index": new_index, "alias": alias_name}})
        
        # Perform alias updates atomically
        if actions:
            client.indices.update_aliases(body={"actions": actions})
        
        # Clean up old indices after a successful alias switch
        try:
            old_indices = client.indices.get_alias(name=alias_name)
            for old_index in old_indices:
                if old_index != new_index:
                    client.indices.delete(index=old_index)
        except elasticsearch.NotFoundError:
            pass
        
        self.stdout.write(self.style.SUCCESS(f"Successfully indexed {success} documents into {new_index}"))
