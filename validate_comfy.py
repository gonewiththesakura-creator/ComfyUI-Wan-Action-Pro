import json
import requests
import sys

def workflow_to_api(workflow_path):
    with open(workflow_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # ComfyUI API expects a dict of node_id -> node_data
    # and node_data must have 'inputs' and 'class_type'
    prompt = {}
    for node in data.get('nodes', []):
        node_id = str(node['id'])
        node_type = node['type']
        
        # Build inputs mapping
        inputs = {}
        # Widgets values
        if 'widgets_values' in node:
            # This mapping is tricky because it's positional in UI but named in API
            # For validation purposes, we just want to see if the server knows these node types.
            pass

        # Links (inputs from other nodes)
        # In UI format, links are a separate list. In API format, they are embedded.
        # This is non-trivial to convert manually without full node spec knowledge.
    
    # Alternative: Send the raw UI JSON to /prompt endpoint? 
    # ComfyUI /prompt endpoint expects "prompt" field to be API format.
    # However, ComfyUI-Manager can "validate" or we can check /object_info for types.
    
    return data # Just return the raw for now to see if we can post it

def test_workflow(workflow_path, server_url):
    with open(workflow_path, 'r', encoding='utf-8') as f:
        workflow = json.load(f)
    
    # ComfyUI-Manager or some extensions allow uploading UI JSON, 
    # but the core API needs API format.
    # Let's try to get /object_info and check if every 'type' in workflow exists.
    
    response = requests.get(f"{server_url}/object_info")
    if response.status_code != 200:
        print(f"Failed to connect to server: {response.status_code}")
        return
    
    object_info = response.json()
    missing_nodes = []
    for node in workflow.get('nodes', []):
        node_type = node['type']
        if node_type not in object_info:
            missing_nodes.append(node_type)
    
    if missing_nodes:
        print(f"MISSING NODES in {workflow_path}: {set(missing_nodes)}")
    else:
        print(f"SUCCESS: All node types in {workflow_path} are available on the server!")

server = "http://192.168.2.202:8188"
test_workflow('fixed_wan_v6.1.json', server)
test_workflow('fixed_motion_transfer.json', server)
test_workflow('fixed_motion_transfer_tiktok.json', server)
