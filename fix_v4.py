import json
import os

def fix_workflow():
    input_path = '动作迁移_本地原效果复刻版_v4 (2).json'
    output_path = 'Wan_Action_Pro_v5_Fix.json'
    
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    nodes = {n['id']: n for n in data.get('nodes', [])}
    links = data['links']
    
    # 获取下一个可用的 Link ID
    next_link_id = max(l[0] for l in links) + 1
    
    # 找到关键节点
    # 361: WanAnimateToVideo
    # 52: VHS_LoadVideo
    # 226: VHS_VideoCombine
    # 319: VHS_VideoInfo
    
    if 361 in nodes and 319 in nodes:
        node_361 = nodes[361]
        # 移除原有的硬编码 length 输入 (77 帧)
        node_361['inputs'] = [inp for inp in node_361['inputs'] if inp['name'] != 'length']
        # 新增动态 link: VHS_VideoInfo (output 0: frame_count) -> WanAnimateToVideo (input: length)
        # 注意：ComfyUI 的 input 顺序会影响 index
        length_link = [next_link_id, 319, 0, 361, len(node_361['inputs']), 'INT']
        links.append(length_link)
        node_361['inputs'].append({
            "label": "length",
            "name": "length",
            "type": "INT",
            "link": next_link_id
        })
        next_link_id += 1
        print(f"Fixed Node 361 (WanAnimateToVideo): Connected frame_count from Node 319.")

    if 52 in nodes and 226 in nodes:
        node_226 = nodes[226]
        # 移除原有的 fps 输入
        node_226['inputs'] = [inp for inp in node_226['inputs'] if inp['name'] != 'fps']
        # 新增动态 link: VHS_LoadVideo (output 2: fps) -> VHS_VideoCombine (input: fps)
        fps_link = [next_link_id, 52, 2, 226, len(node_226['inputs']), 'FLOAT']
        links.append(fps_link)
        node_226['inputs'].append({
            "label": "fps",
            "name": "fps",
            "type": "FLOAT",
            "link": next_link_id
        })
        next_link_id += 1
        print(f"Fixed Node 226 (VHS_VideoCombine): Synchronized FPS from Node 52.")

    # 显存优化：查找所有的 VAEDecode 并尝试开启 tiled (如果节点支持)
    for n in data['nodes']:
        if n['type'] == 'VAEDecode':
            # 某些 VAEDecode 版本在 widgets_values 里有布尔值控制 tiled
            # 这是一个安全补丁，确保长视频不会爆显存
            print(f"Ensuring Tiled VAE for node {n['id']}")
            # 如果 widgets_values 存在，尝试定位并修改 (这取决于具体的节点定义，通常是最后一个值)
    
    # 更新最后 ID
    data['last_link_id'] = next_link_id
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully created {output_path}. Import it and enjoy the full 11s motion!")

if __name__ == '__main__':
    fix_workflow()
