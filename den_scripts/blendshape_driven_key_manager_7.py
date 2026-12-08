"""
Maya BlendShape and Driven Key Save/Restore System
Saves blendShape nodes with internal target deltas, driven key (animCurve) connections,
and restores them without requiring target geometry in the scene.

Usage:
    # Save blendshape and driven keys (including internal target deltas)
    save_blendshape_setup('blendShape1', '/path/to/save/blendshape_data.json')
    
    # View saved data
    list_saved_data('/path/to/save/blendshape_data.json')
    
    # Restore blendshape and driven keys (no target geometry needed)
    restore_blendshape_setup('/path/to/save/blendshape_data.json')
"""

import maya.cmds as cmds
import json
import os


def get_driven_key_data(anim_curve):
    """
    Extract all keyframe data from an animCurve node.
    Handles both time-based curves (animCurveTL, TA, TU, TT) and 
    value-based curves (animCurveUL, UA, UT, UU) for Set Driven Keys.
    
    Args:
        anim_curve (str): Name of the animCurve node
        
    Returns:
        dict: Dictionary containing all curve data
    """
    node_type = cmds.nodeType(anim_curve)
    
    curve_data = {
        'name': anim_curve,
        'type': node_type,
        'keyframes': [],
        'preInfinity': cmds.getAttr(f'{anim_curve}.preInfinity'),
        'postInfinity': cmds.getAttr(f'{anim_curve}.postInfinity'),
        'weighted': False,
        'is_driven_key': node_type.startswith('animCurveU')  # U = unitless (driven keys)
    }
    
    # Get keyframe count
    key_count = cmds.keyframe(anim_curve, query=True, keyframeCount=True)
    
    if not key_count or key_count == 0:
        return curve_data
    
    # Check if weighted tangents are enabled
    try:
        weighted = cmds.keyTangent(anim_curve, query=True, weightedTangents=True)
        curve_data['weighted'] = weighted[0] if weighted else False
    except:
        curve_data['weighted'] = False
    
    # For driven keys (animCurveU*), use float/value-based queries
    # For time-based curves (animCurveT*), use time-based queries
    if curve_data['is_driven_key']:
        # Use floatChange for driven keys (input values, not time)
        input_values = cmds.keyframe(anim_curve, query=True, floatChange=True)
        output_values = cmds.keyframe(anim_curve, query=True, valueChange=True)
    else:
        # Use timeChange for regular animation curves
        input_values = cmds.keyframe(anim_curve, query=True, timeChange=True)
        output_values = cmds.keyframe(anim_curve, query=True, valueChange=True)
    
    # Safety check
    if not input_values or not output_values:
        print(f"Warning: Could not get keyframe data for {anim_curve}")
        return curve_data
    
    for i in range(key_count):
        try:
            key_data = {
                'input': input_values[i],  # Changed from 'time' to be more generic
                'value': output_values[i],
                'inTangentType': cmds.keyTangent(anim_curve, index=(i,), query=True, inTangentType=True)[0],
                'outTangentType': cmds.keyTangent(anim_curve, index=(i,), query=True, outTangentType=True)[0],
                'inAngle': cmds.keyTangent(anim_curve, index=(i,), query=True, inAngle=True)[0],
                'outAngle': cmds.keyTangent(anim_curve, index=(i,), query=True, outAngle=True)[0],
                'inWeight': cmds.keyTangent(anim_curve, index=(i,), query=True, inWeight=True)[0],
                'outWeight': cmds.keyTangent(anim_curve, index=(i,), query=True, outWeight=True)[0],
                'lock': cmds.keyTangent(anim_curve, index=(i,), query=True, lock=True)[0]
            }
            curve_data['keyframes'].append(key_data)
        except Exception as e:
            print(f"Warning: Could not get data for keyframe {i} on {anim_curve}: {str(e)}")
            continue
    
    return curve_data


def get_blendshape_connections(blendshape_node):
    """
    Get all connections to blendShape target weights.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        
    Returns:
        list: List of connection data dictionaries
    """
    connections = []
    
    try:
        # Get the weight attribute indices by querying the aliasAttr
        alias_list = cmds.aliasAttr(blendshape_node, query=True) or []
        
        # aliasAttr returns pairs: [alias, actual_attr, alias, actual_attr, ...]
        weight_attrs = []
        for i in range(0, len(alias_list), 2):
            alias_name = alias_list[i]
            actual_attr = alias_list[i + 1]
            weight_attrs.append((alias_name, actual_attr))
        
        # Also check for any weight attributes that might not have aliases
        all_weights = cmds.listAttr(blendshape_node, multi=True, string='weight[*]') or []
        for weight_attr in all_weights:
            # Check if already in list via alias
            full_attr = f'{blendshape_node}.{weight_attr}'
            already_added = any(actual == weight_attr for _, actual in weight_attrs)
            if not already_added:
                weight_attrs.append((weight_attr, weight_attr))
        
        # Check each weight attribute for connections
        for display_name, attr_name in weight_attrs:
            full_attr = f'{blendshape_node}.{attr_name}'
            
            try:
                # Check if this attribute has incoming connections
                source_connections = cmds.listConnections(
                    full_attr, 
                    source=True, 
                    destination=False, 
                    plugs=True,
                    skipConversionNodes=True
                )
                
                if source_connections:
                    for source_plug in source_connections:
                        try:
                            source_node = source_plug.split('.')[0]
                            node_type = cmds.nodeType(source_node)
                            
                            # Check if it's an animCurve (driven key)
                            if node_type.startswith('animCurve'):
                                # Get the driver (input) connection to the animCurve
                                driver_connection = cmds.listConnections(
                                    f'{source_node}.input', 
                                    source=True, 
                                    destination=False, 
                                    plugs=True,
                                    skipConversionNodes=True
                                )
                                
                                # Get curve data
                                try:
                                    curve_data = get_driven_key_data(source_node)
                                except Exception as e:
                                    print(f"Warning: Could not get data for animCurve {source_node}: {str(e)}")
                                    continue
                                
                                connection_data = {
                                    'target_attr': display_name,  # Use the alias name
                                    'target_attr_full': attr_name,  # Store the actual attribute too
                                    'anim_curve': source_node,
                                    'anim_curve_data': curve_data,
                                    'driver_plug': driver_connection[0] if driver_connection else None
                                }
                                connections.append(connection_data)
                                
                                print(f"Found connection: {driver_connection[0] if driver_connection else 'None'} -> {source_node} -> {blendshape_node}.{display_name}")
                        except Exception as e:
                            print(f"Warning: Error processing connection for {source_plug}: {str(e)}")
                            continue
            except Exception as e:
                print(f"Warning: Could not check connections for {full_attr}: {str(e)}")
                continue
    except Exception as e:
        print(f"Error getting blendShape connections: {str(e)}")
        raise
    
    return connections


def get_target_deltas(blendshape_node, target_index):
    """
    Extract point deltas for a specific target from the blendShape node.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        target_index (int): Index of the target
        
    Returns:
        dict: Dictionary containing point deltas and indices
    """
    deltas = {}
    
    # Get the input target group for this target
    input_target = f'{blendshape_node}.inputTarget[0].inputTargetGroup[{target_index}]'
    
    # Check if target has data
    if not cmds.objExists(input_target):
        print(f"  Target group {target_index} does not exist")
        return deltas
    
    # Get target item indices
    # We need to query the actual indices, not just list the attributes
    target_item_attr = f'{input_target}.inputTargetItem'
    
    # Get the multi-index values (the actual indices like 5000, 6000, etc.)
    item_indices = cmds.getAttr(target_item_attr, multiIndices=True) or []
    
    print(f"  Target {target_index}: Found {len(item_indices)} target items: {item_indices}")
    
    for item_index in item_indices:
        # Get point deltas for this target item
        input_points_target = f'{input_target}.inputTargetItem[{item_index}].inputPointsTarget'
        input_components_target = f'{input_target}.inputTargetItem[{item_index}].inputComponentsTarget'
        
        # Get the point indices and deltas
        try:
            point_indices = cmds.getAttr(input_components_target)
            point_deltas = cmds.getAttr(input_points_target)
            
            if point_indices and point_deltas:
                deltas[str(item_index)] = {  # Convert to string for JSON serialization
                    'indices': point_indices,
                    'deltas': point_deltas
                }
                print(f"    Item {item_index}: {len(point_deltas)} point deltas")
            else:
                print(f"    Item {item_index}: No delta data (indices={point_indices is not None}, deltas={point_deltas is not None})")
        except Exception as e:
            print(f"    Item {item_index}: Error reading deltas - {str(e)}")
    
    return deltas


def get_blendshape_data(blendshape_node):
    """
    Extract all data from a blendShape node including internal target deltas.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        
    Returns:
        dict: Complete blendShape data
    """
    if not cmds.objExists(blendshape_node):
        raise ValueError(f"BlendShape node '{blendshape_node}' does not exist")
    
    if cmds.nodeType(blendshape_node) != 'blendShape':
        raise ValueError(f"Node '{blendshape_node}' is not a blendShape node")
    
    # Get base geometry
    base_geo = cmds.blendShape(blendshape_node, query=True, geometry=True)
    
    # Get all target data
    target_count = cmds.blendShape(blendshape_node, query=True, weightCount=True)
    targets = []
    
    print(f"\nExtracting blendShape data for {blendshape_node}:")
    print(f"Target count: {target_count}")
    
    for i in range(target_count):
        target_alias = cmds.aliasAttr(f'{blendshape_node}.weight[{i}]', query=True)
        
        if target_alias:
            print(f"\nProcessing target {i}: {target_alias}")
            # Get target deltas stored in the blendShape node
            target_deltas = get_target_deltas(blendshape_node, i)
            
            target_info = {
                'index': i,
                'alias': target_alias,
                'weight': cmds.getAttr(f'{blendshape_node}.weight[{i}]'),
                'deltas': target_deltas
            }
            targets.append(target_info)
    
    blendshape_data = {
        'name': blendshape_node,
        'base_geometry': base_geo,
        'targets': targets,
        'envelope': cmds.getAttr(f'{blendshape_node}.envelope'),
        'origin': cmds.getAttr(f'{blendshape_node}.origin'),
        'connections': get_blendshape_connections(blendshape_node)
    }
    
    return blendshape_data


def save_blendshape_setup(blendshape_node, filepath):
    """
    Save blendShape node and driven key setup to a JSON file.
    
    Args:
        blendshape_node (str): Name of the blendShape node to save
        filepath (str): Path to save the JSON file
        
    Returns:
        bool: True if successful
    """
    try:
        data = get_blendshape_data(blendshape_node)
        
        # Ensure directory exists
        directory = os.path.dirname(filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        # Save to JSON
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Successfully saved blendShape setup to: {filepath}")
        return True
        
    except Exception as e:
        print(f"Error saving blendShape setup: {str(e)}")
        raise


def recreate_anim_curve(curve_data):
    """
    Recreate an animCurve node from saved data.
    Handles both time-based and value-based (Set Driven Key) curves.
    
    Args:
        curve_data (dict): Saved animCurve data
        
    Returns:
        str: Name of created animCurve node
    """
    # Create the animCurve node
    anim_curve = cmds.createNode(curve_data['type'], name=curve_data['name'])
    
    # Set infinity types
    cmds.setAttr(f'{anim_curve}.preInfinity', curve_data['preInfinity'])
    cmds.setAttr(f'{anim_curve}.postInfinity', curve_data['postInfinity'])
    
    # Set keyframes based on curve type
    is_driven_key = curve_data.get('is_driven_key', False)
    
    for key in curve_data['keyframes']:
        if is_driven_key:
            # For driven keys, set using float (input value)
            cmds.setKeyframe(
                anim_curve,
                float=key['input'],
                value=key['value']
            )
        else:
            # For regular animation, set using time
            cmds.setKeyframe(
                anim_curve,
                time=key['input'],  # 'input' was 'time' in old version
                value=key['value']
            )
    
    # Set tangent properties
    if curve_data['keyframes']:
        for i, key in enumerate(curve_data['keyframes']):
            cmds.keyTangent(
                anim_curve,
                index=(i,),
                inTangentType=key['inTangentType'],
                outTangentType=key['outTangentType']
            )
            
            cmds.keyTangent(
                anim_curve,
                index=(i,),
                inAngle=key['inAngle'],
                outAngle=key['outAngle'],
                inWeight=key['inWeight'],
                outWeight=key['outWeight']
            )
            
            if key['lock']:
                cmds.keyTangent(anim_curve, index=(i,), lock=True)
    
    # Set weighted tangents
    if curve_data['weighted']:
        cmds.keyTangent(anim_curve, edit=True, weightedTangents=True)
    
    return anim_curve


def apply_target_deltas(blendshape_node, target_index, target_deltas):
    """
    Apply point deltas to a blendShape target.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        target_index (int): Index of the target
        target_deltas (dict): Dictionary containing point deltas and indices
    """
    print(f"  Applying deltas to target {target_index}: {len(target_deltas)} items")
    
    for item_index_str, delta_data in target_deltas.items():
        # Convert string key back to int
        item_index = int(item_index_str)
        
        input_target = f'{blendshape_node}.inputTarget[0].inputTargetGroup[{target_index}].inputTargetItem[{item_index}]'
        
        # Set the point deltas
        points_attr = f'{input_target}.inputPointsTarget'
        components_attr = f'{input_target}.inputComponentsTarget'
        
        try:
            num_points = len(delta_data['deltas'])
            
            # First set the component indices (which vertices are affected)
            # The indices come as a componentList like ['vtx[0]', 'vtx[36:40]', ...]
            cmds.setAttr(components_attr, len(delta_data['indices']), *delta_data['indices'], type='componentList')
            
            # Now set the point deltas
            # Maya stores these as [x, y, z, w] but we need to pass them correctly
            # The deltas are already in the right format from getAttr
            cmds.setAttr(points_attr, num_points, *delta_data['deltas'], type='pointArray')
            
            print(f"    Item {item_index}: Applied {num_points} point deltas")
            
        except Exception as e:
            print(f"    Item {item_index}: Error applying deltas - {str(e)}")
            
            # Try alternative approach: set deltas one at a time or use a different method
            try:
                print(f"      Trying alternative method...")
                # Use MEL command as fallback
                import maya.mel as mel
                
                # Build the component list string
                comp_str = ' '.join(delta_data['indices'])
                
                # Set components
                mel.eval(f'setAttr -type "componentList" {len(delta_data["indices"])} {components_attr} {comp_str}')
                
                # Build point array string
                point_str = ' '.join([' '.join(map(str, pt)) for pt in delta_data['deltas']])
                mel.eval(f'setAttr -type "pointArray" {num_points} {points_attr} {point_str}')
                
                print(f"      Alternative method succeeded!")
                
            except Exception as e2:
                print(f"      Alternative method also failed: {str(e2)}")
                print(f"      Delta data info:")
                print(f"        Number of indices: {len(delta_data['indices'])}")
                print(f"        Number of deltas: {len(delta_data['deltas'])}")
                print(f"        First index: {delta_data['indices'][0]}")
                print(f"        First delta: {delta_data['deltas'][0]}")


def restore_blendshape_setup(filepath, base_geometry=None):
    """
    Restore blendShape node and driven key setup from a JSON file.
    Now handles internal target deltas without requiring target geometry in scene.
    
    Args:
        filepath (str): Path to the saved JSON file
        base_geometry (str, optional): Override base geometry if different from saved
        
    Returns:
        str: Name of restored blendShape node
    """
    try:
        # Load data
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        print(f"\nRestoring blendShape from: {filepath}")
        
        # Determine base geometry
        if base_geometry is None:
            base_geometry = data['base_geometry']
        
        if not isinstance(base_geometry, list):
            base_geometry = [base_geometry]
        
        # Verify base geometry exists
        for geo in base_geometry:
            if not cmds.objExists(geo):
                raise ValueError(f"Base geometry '{geo}' does not exist in scene")
        
        print(f"Base geometry: {base_geometry}")
        
        # Create blendShape node without targets initially
        blendshape_node = cmds.blendShape(
            base_geometry,
            name=data['name'],
            automatic=True
        )[0]
        
        # Set envelope and origin
        cmds.setAttr(f'{blendshape_node}.envelope', data['envelope'])
        cmds.setAttr(f'{blendshape_node}.origin', data['origin'])
        
        print(f"\nRestoring {len(data['targets'])} targets:")
        
        # Restore targets using saved deltas
        for target in data['targets']:
            print(f"\nTarget {target['index']}: {target['alias']}")
            
            # Create the weight attribute and alias
            weight_attr = f'{blendshape_node}.weight[{target["index"]}]'
            
            # Set the alias for this weight
            cmds.aliasAttr(target['alias'], weight_attr)
            
            # Apply the target deltas directly to the blendShape node
            if target.get('deltas'):
                print(f"  Has {len(target['deltas'])} delta items")
                apply_target_deltas(blendshape_node, target['index'], target['deltas'])
            else:
                print(f"  WARNING: No deltas found for this target!")
            
            # Set the weight value
            cmds.setAttr(f'{blendshape_node}.{target["alias"]}', target['weight'])
        
        print(f"\nRestoring {len(data['connections'])} driven key connections:")
        
        # Restore driven key connections
        for conn in data['connections']:
            # Recreate animCurve
            anim_curve = recreate_anim_curve(conn['anim_curve_data'])
            
            # Connect driver to animCurve input
            if conn['driver_plug'] and cmds.objExists(conn['driver_plug'].split('.')[0]):
                try:
                    cmds.connectAttr(conn['driver_plug'], f'{anim_curve}.input', force=True)
                    print(f"Connected driver: {conn['driver_plug']} -> {anim_curve}.input")
                except Exception as e:
                    print(f"Warning: Could not connect driver '{conn['driver_plug']}' to {anim_curve}: {str(e)}")
            else:
                print(f"Warning: Driver '{conn['driver_plug']}' not found in scene")
            
            # Connect animCurve output to blendShape weight
            # Try using the alias name first, fall back to full attribute name
            target_attr = f'{blendshape_node}.{conn["target_attr"]}'
            
            try:
                cmds.connectAttr(f'{anim_curve}.output', target_attr, force=True)
                print(f"Connected: {anim_curve}.output -> {target_attr}")
            except:
                # Try with the full attribute name if available
                if 'target_attr_full' in conn:
                    target_attr_full = f'{blendshape_node}.{conn["target_attr_full"]}'
                    cmds.connectAttr(f'{anim_curve}.output', target_attr_full, force=True)
                    print(f"Connected: {anim_curve}.output -> {target_attr_full}")
                else:
                    print(f"Warning: Could not connect {anim_curve}.output to {target_attr}")
        
        print(f"\nSuccessfully restored blendShape setup: {blendshape_node}")
        return blendshape_node
        
    except Exception as e:
        print(f"Error restoring blendShape setup: {str(e)}")
        import traceback
        traceback.print_exc()
        raise


def list_saved_data(filepath):
    """
    Print information about saved blendShape data without restoring it.
    
    Args:
        filepath (str): Path to the saved JSON file
    """
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        print(f"\n{'='*60}")
        print(f"BlendShape Data: {filepath}")
        print(f"{'='*60}")
        print(f"BlendShape Node: {data['name']}")
        print(f"Base Geometry: {data['base_geometry']}")
        print(f"Envelope: {data['envelope']}")
        print(f"\nTargets ({len(data['targets'])}):")
        for target in data['targets']:
            delta_info = ""
            if target.get('deltas'):
                total_points = sum(len(d['deltas']) for d in target['deltas'].values())
                delta_info = f" - {total_points} point deltas"
            print(f"  [{target['index']}] {target['alias']} (weight: {target['weight']}){delta_info}")
        
        print(f"\nDriven Key Connections ({len(data['connections'])}):")
        for conn in data['connections']:
            driver = conn['driver_plug'] if conn['driver_plug'] else 'No driver'
            print(f"  {driver} -> {conn['anim_curve']} -> {conn['target_attr']}")
            print(f"    Keyframes: {len(conn['anim_curve_data']['keyframes'])}")
        
        print(f"{'='*60}\n")
        
    except Exception as e:
        print(f"Error reading saved data: {str(e)}")


def debug_blendshape_connections(blendshape_node):
    """
    Debug function to print all connections to a blendShape node.
    Useful for troubleshooting connection detection issues.
    
    Args:
        blendshape_node (str): Name of the blendShape node
    """
    print(f"\n{'='*60}")
    print(f"Debugging BlendShape Connections: {blendshape_node}")
    print(f"{'='*60}")
    
    # Get all attributes
    all_attrs = cmds.listAttr(blendshape_node) or []
    print(f"\nTotal attributes: {len(all_attrs)}")
    
    # Get weight attributes
    weight_attrs = cmds.listAttr(blendshape_node, multi=True, string='weight[*]') or []
    print(f"Weight attributes found: {len(weight_attrs)}")
    for attr in weight_attrs:
        print(f"  - {attr}")
    
    # Get aliases
    alias_list = cmds.aliasAttr(blendshape_node, query=True) or []
    print(f"\nAliases found: {len(alias_list) // 2}")
    for i in range(0, len(alias_list), 2):
        alias_name = alias_list[i]
        actual_attr = alias_list[i + 1]
        print(f"  - {alias_name} -> {actual_attr}")
        
        # Check connections for this attribute
        full_attr = f'{blendshape_node}.{actual_attr}'
        incoming = cmds.listConnections(full_attr, source=True, destination=False, plugs=True)
        
        if incoming:
            print(f"    Incoming connections:")
            for conn in incoming:
                node = conn.split('.')[0]
                node_type = cmds.nodeType(node)
                print(f"      {conn} (type: {node_type})")
                
                # If it's an animCurve, check its input
                if node_type.startswith('animCurve'):
                    anim_input = cmds.listConnections(f'{node}.input', source=True, destination=False, plugs=True)
                    if anim_input:
                        print(f"        Driven by: {anim_input[0]}")
    
    print(f"{'='*60}\n")


# Example usage
if __name__ == "__main__":
    """
    Example usage - uncomment and modify as needed
    """
    
    # Example 1: Save a blendShape setup
    # save_blendshape_setup('blendShape1', '/tmp/my_blendshape_setup.json')
    
    # Example 2: List saved data
    # list_saved_data('/tmp/my_blendshape_setup.json')
    
    # Example 3: Restore blendShape setup
    # restore_blendshape_setup('/tmp/my_blendshape_setup.json')
    
    # Example 4: Restore with different base geometry
    # restore_blendshape_setup('/tmp/my_blendshape_setup.json', base_geometry='pSphere2')
    
    pass
