import json

def absolute_fix(input_path, output_path):
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    nodes = data.get('nodes', [])
    for node in nodes:
        # Fix Math nodes
        if node['type'] == 'SimpleMathDual+':
            node['type'] = 'easy simpleMathDual'
        
        # Fix LoRA names to match newly downloaded files
        if node['type'] == 'WanVideoLoraSelectMulti':
            if 'widgets_values' in node:
                # Update LoRA names if they look like the lightning or fast ones
                for i, val in enumerate(node['widgets_values']):
                    if isinstance(val, str):
                        if 'Wan2.2-Lightning' in val:
                            node['widgets_values'][i] = 'Wan2.2-Lightning_I2V-A14B-4steps-lora_LOW_fp16.safetensors'
                        elif 'FastWan' in val:
                            node['widgets_values'][i] = 'FastWan_T2V_14B_480p_lora_rank_128_bf16.safetensors'
        
        # Ensure Checkpoint loaders are pointing to existing files (optional, but safer)
        
    data['nodes'] = nodes
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print(f"Generated {output_path}")

absolute_fix('wired_wan_v6.1.json', 'READY_wan_v6.1.json')
absolute_fix('wired_motion_transfer.json', 'READY_motion_transfer.json')
absolute_fix('wired_motion_transfer_tiktok.json', 'READY_motion_transfer_tiktok.json')
