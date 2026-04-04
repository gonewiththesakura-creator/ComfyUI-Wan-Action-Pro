import json

def de_wireless(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    nodes = data.get('nodes', [])
    links = data.get('links', [])
    
    # 1. Map all SetNodes to their source (the node supplying the input to the SetNode)
    # SetNode index 0 is usually the input.
    set_node_map = {} # tag/title -> (source_node_id, source_output_index)
    
    for node in nodes:
        if node['type'] in ['SetNode', 'AnythingEverywhere']:
            node_id = node['id']
            # Try to get the tag/identifier (usually in widgets_values[0] or title)
            tag = node.get('title', str(node_id))
            if 'widgets_values' in node and node['widgets_values']:
                tag = str(node['widgets_values'][0])
            
            # Find what is connected to this SetNode's input
            for l in links:
                if l[3] == node_id: # target is this set node
                    set_node_map[tag] = (l[1], l[2]) # source_node, source_output
                    break
    
    # 2. Find all GetNodes and their target connections
    new_links = []
    get_node_ids = set()
    for node in nodes:
        if node['type'] in ['GetNode', 'AnythingSomewhere']:
            get_node_ids.add(node['id'])
    
    for l in links:
        # l = [link_id, origin_node, origin_out_idx, target_node, target_in_idx, type]
        origin_node = l[1]
        if origin_node in get_node_ids:
            # This link comes from a GetNode. We need to rewire it to the SetNode's source.
            node_obj = next(n for n in nodes if n['id'] == origin_node)
            tag = node_obj.get('title', str(origin_node))
            if 'widgets_values' in node_obj and node_obj['widgets_values']:
                tag = str(node_obj['widgets_values'][0])
            
            if tag in set_node_map:
                real_src_node, real_src_out = set_node_map[tag]
                l[1] = real_src_node
                l[2] = real_src_out
                new_links.append(l)
            else:
                # If no matching SetNode, this link will be broken/removed
                continue
        elif l[3] in get_node_ids or l[3] in [n['id'] for n in nodes if n['type'] in ['SetNode', 'AnythingEverywhere']]:
            # This link goes TO a wireless node, remove it
            continue
        else:
            new_links.append(l)
            
    # 3. Remove all wireless nodes
    new_nodes = [n for n in nodes if n['type'] not in ['SetNode', 'GetNode', 'AnythingEverywhere', 'AnythingSomewhere']]
    
    data['nodes'] = new_nodes
    data['links'] = new_links
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print(f"Successfully converted {input_path} to Wired version: {output_path}")

# Run for all 3
try:
    de_wireless('final_fixed_wan_v6.1.json', 'wired_wan_v6.1.json')
    de_wireless('final_fixed_motion_transfer.json', 'wired_motion_transfer.json')
    de_wireless('final_fixed_motion_transfer_tiktok.json', 'wired_motion_transfer_tiktok.json')
except Exception as e:
    print(f"Error during conversion: {e}")
