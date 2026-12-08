"""
Mirror BlendShape Targets and Driven Keys from Left to Right

This script mirrors blendShape targets that begin with 'L_' to create 'R_' counterparts.
It uses Maya's built-in blendShape mirroring to handle vertex mapping correctly.
It also duplicates the driven key (animCurve) setups and connects them to the right-side drivers.

Usage:
    mirror_blendshape_left_to_right('blendShape1')
"""

import maya.cmds as cmds
import maya.mel as mel


def mirror_blendshape_target(blendshape_node, source_target_index, source_target_name, dest_target_name, mirror_axis='x'):
    """
    Mirror a blendShape target using Maya's blendShape flipTarget command.
    This is the exact same method the Shape Editor uses.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        source_target_index (int): Index of the source target
        source_target_name (str): Name of the source target
        dest_target_name (str): Name of the destination target
        mirror_axis (str): Axis to mirror across (default 'x')
        
    Returns:
        int: Index of the created target, or None if failed
    """
    # Get base geometry
    base_geo = cmds.blendShape(blendshape_node, query=True, geometry=True)
    if not base_geo:
        return None
    
    base_mesh = base_geo[0]
    
    # Get next available weight index
    next_index = get_next_available_weight_index(blendshape_node)
    
    try:
        # Step 1: Copy the source target data to create the destination target
        # First, create the alias for the new target
        weight_attr = f'{blendshape_node}.weight[{next_index}]'
        cmds.aliasAttr(dest_target_name, weight_attr)
        
        # Step 2: Copy the target data from source to destination
        source_input_target = f'{blendshape_node}.inputTarget[0].inputTargetGroup[{source_target_index}]'
        dest_input_target = f'{blendshape_node}.inputTarget[0].inputTargetGroup[{next_index}]'
        
        # Get all inputTargetItem indices from source
        item_indices = cmds.getAttr(f'{source_input_target}.inputTargetItem', multiIndices=True) or []
        
        if not item_indices:
            print(f"    Warning: No target data found for {source_target_name}")
            cmds.aliasAttr(weight_attr, remove=True)
            return None
        
        # Copy each inputTargetItem
        for item_idx in item_indices:
            source_item = f'{source_input_target}.inputTargetItem[{item_idx}]'
            dest_item = f'{dest_input_target}.inputTargetItem[{item_idx}]'
            
            # Copy inputPointsTarget
            source_points = f'{source_item}.inputPointsTarget'
            dest_points = f'{dest_item}.inputPointsTarget'
            
            try:
                point_data = cmds.getAttr(source_points)
                if point_data:
                    cmds.setAttr(dest_points, len(point_data), *point_data, type='pointArray')
            except:
                pass
            
            # Copy inputComponentsTarget
            source_components = f'{source_item}.inputComponentsTarget'
            dest_components = f'{dest_item}.inputComponentsTarget'
            
            try:
                comp_data = cmds.getAttr(source_components)
                if comp_data:
                    cmds.setAttr(dest_components, len(comp_data), *comp_data, type='componentList')
            except:
                pass
        
        # Step 3: Use Maya's flipTarget command to flip the copied target
        # Syntax: flipTarget=[geometryIndex, targetIndex]
        # geometryIndex is always 0 for the first (and usually only) base geometry
        # targetIndex is the index of the target to flip
        axis_upper = mirror_axis.upper()
        
        cmds.blendShape(
            blendshape_node,
            edit=True,
            flipTarget=[0, next_index],
            symmetrySpace=1,
            symmetryAxis=axis_upper
        )
        
        print(f"    Successfully flipped target using flipTarget command")
        
        # Set weight to 0
        cmds.setAttr(f'{blendshape_node}.{dest_target_name}', 0.0)
        
        return next_index
        
    except Exception as e:
        print(f"    Error mirroring target: {str(e)}")
        import traceback
        traceback.print_exc()
        
        # Clean up the created alias if it exists
        try:
            cmds.aliasAttr(f'{blendshape_node}.weight[{next_index}]', remove=True)
        except:
            pass
        
        return None


def mirror_point_deltas(deltas, mirror_axis='x'):
    """
    Mirror point delta data across the specified axis.
    
    Args:
        deltas (list): List of point deltas [[x, y, z, w], ...]
        mirror_axis (str): Axis to mirror across ('x', 'y', or 'z')
        
    Returns:
        list: Mirrored point deltas
    """
    mirrored = []
    axis_index = {'x': 0, 'y': 1, 'z': 2}.get(mirror_axis.lower(), 0)
    
    print(f"    Mirroring {len(deltas)} point deltas on axis {mirror_axis} (index {axis_index})")
    if deltas:
        print(f"    Sample delta before: {deltas[0]}")
    
    for delta in deltas:
        # Delta format is [x, y, z, w] where w is usually 1.0
        # Make a deep copy and negate the appropriate axis
        if isinstance(delta, (list, tuple)):
            mirrored_delta = [delta[0], delta[1], delta[2], delta[3]]
            mirrored_delta[axis_index] = -mirrored_delta[axis_index]
        else:
            # Shouldn't happen, but handle it
            mirrored_delta = delta
        
        mirrored.append(mirrored_delta)
    
    if mirrored:
        print(f"    Sample delta after:  {mirrored[0]}")
    
    return mirrored


def get_target_deltas(blendshape_node, target_index):
    """
    Extract point deltas for a specific target from the blendShape node.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        target_index (int): Index of the target
        
    Returns:
        dict: Dictionary containing point deltas and indices per item
    """
    deltas = {}
    
    # Get the input target group for this target
    input_target = f'{blendshape_node}.inputTarget[0].inputTargetGroup[{target_index}]'
    
    # Check if target has data
    if not cmds.objExists(input_target):
        return deltas
    
    # Get target item indices (usually 6000 for full weight)
    target_item_attr = f'{input_target}.inputTargetItem'
    item_indices = cmds.getAttr(target_item_attr, multiIndices=True) or []
    
    for item_index in item_indices:
        # Get point deltas for this target item
        input_points_target = f'{input_target}.inputTargetItem[{item_index}].inputPointsTarget'
        input_components_target = f'{input_target}.inputTargetItem[{item_index}].inputComponentsTarget'
        
        try:
            point_indices = cmds.getAttr(input_components_target)
            point_deltas = cmds.getAttr(input_points_target)
            
            if point_indices and point_deltas:
                deltas[item_index] = {
                    'indices': point_indices,
                    'deltas': point_deltas
                }
        except:
            pass
    
    return deltas


def apply_target_deltas(blendshape_node, target_index, target_deltas):
    """
    Apply point deltas to a blendShape target.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        target_index (int): Index of the target
        target_deltas (dict): Dictionary containing point deltas and indices
    """
    for item_index, delta_data in target_deltas.items():
        input_target = f'{blendshape_node}.inputTarget[0].inputTargetGroup[{target_index}].inputTargetItem[{item_index}]'
        
        points_attr = f'{input_target}.inputPointsTarget'
        components_attr = f'{input_target}.inputComponentsTarget'
        
        try:
            num_points = len(delta_data['deltas'])
            
            # Set component indices
            cmds.setAttr(components_attr, len(delta_data['indices']), *delta_data['indices'], type='componentList')
            
            # Set point deltas
            cmds.setAttr(points_attr, num_points, *delta_data['deltas'], type='pointArray')
            
        except Exception as e:
            # Try MEL fallback
            try:
                comp_str = ' '.join(delta_data['indices'])
                mel.eval(f'setAttr -type "componentList" {len(delta_data["indices"])} {components_attr} {comp_str}')
                
                point_str = ' '.join([' '.join(map(str, pt)) for pt in delta_data['deltas']])
                mel.eval(f'setAttr -type "pointArray" {num_points} {points_attr} {point_str}')
            except Exception as e2:
                print(f"    Error applying deltas: {str(e2)}")


def get_driven_key_data(anim_curve):
    """
    Extract all keyframe data from an animCurve node.
    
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
        'is_driven_key': node_type.startswith('animCurveU')
    }
    
    # Get keyframe count
    key_count = cmds.keyframe(anim_curve, query=True, keyframeCount=True)
    
    if not key_count or key_count == 0:
        return curve_data
    
    # Check weighted tangents
    try:
        weighted = cmds.keyTangent(anim_curve, query=True, weightedTangents=True)
        curve_data['weighted'] = weighted[0] if weighted else False
    except:
        pass
    
    # Get keyframe data
    if curve_data['is_driven_key']:
        input_values = cmds.keyframe(anim_curve, query=True, floatChange=True)
        output_values = cmds.keyframe(anim_curve, query=True, valueChange=True)
    else:
        input_values = cmds.keyframe(anim_curve, query=True, timeChange=True)
        output_values = cmds.keyframe(anim_curve, query=True, valueChange=True)
    
    if not input_values or not output_values:
        return curve_data
    
    for i in range(key_count):
        try:
            key_data = {
                'input': input_values[i],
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
        except:
            continue
    
    return curve_data


def recreate_anim_curve(curve_data, new_name=None):
    """
    Recreate an animCurve node from saved data.
    
    Args:
        curve_data (dict): Saved animCurve data
        new_name (str): Optional new name for the curve
        
    Returns:
        str: Name of created animCurve node
    """
    name = new_name if new_name else curve_data['name']
    anim_curve = cmds.createNode(curve_data['type'], name=name)
    
    # Set infinity types
    cmds.setAttr(f'{anim_curve}.preInfinity', curve_data['preInfinity'])
    cmds.setAttr(f'{anim_curve}.postInfinity', curve_data['postInfinity'])
    
    # Set keyframes
    is_driven_key = curve_data.get('is_driven_key', False)
    
    for key in curve_data['keyframes']:
        if is_driven_key:
            cmds.setKeyframe(anim_curve, float=key['input'], value=key['value'])
        else:
            cmds.setKeyframe(anim_curve, time=key['input'], value=key['value'])
    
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


def get_next_available_weight_index(blendshape_node):
    """
    Find the next available weight index on a blendShape node.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        
    Returns:
        int: Next available index
    """
    target_count = cmds.blendShape(blendshape_node, query=True, weightCount=True)
    
    # Check which indices are actually in use
    used_indices = []
    for i in range(target_count):
        alias = cmds.aliasAttr(f'{blendshape_node}.weight[{i}]', query=True)
        if alias:
            used_indices.append(i)
    
    # Find next available
    if not used_indices:
        return 0
    
    return max(used_indices) + 1


def mirror_blendshape_left_to_right(blendshape_node, mirror_axis='x'):
    """
    Mirror all L_ prefixed blendShape targets and their driven keys to R_ counterparts.
    Uses Maya's built-in blendShape mirroring functionality.
    
    Args:
        blendshape_node (str): Name of the blendShape node
        mirror_axis (str): Axis to mirror across (default 'x')
        
    Returns:
        dict: Summary of mirrored targets and connections
    """
    if not cmds.objExists(blendshape_node):
        raise ValueError(f"BlendShape node '{blendshape_node}' does not exist")
    
    if cmds.nodeType(blendshape_node) != 'blendShape':
        raise ValueError(f"Node '{blendshape_node}' is not a blendShape node")
    
    print(f"\n{'='*70}")
    print(f"Mirroring BlendShape Targets: {blendshape_node}")
    print(f"Using Maya's built-in mirror functionality")
    print(f"{'='*70}\n")
    
    results = {
        'mirrored_targets': [],
        'skipped_targets': [],
        'mirrored_connections': [],
        'skipped_connections': []
    }
    
    # Get all targets
    target_count = cmds.blendShape(blendshape_node, query=True, weightCount=True)
    
    for i in range(target_count):
        target_alias = cmds.aliasAttr(f'{blendshape_node}.weight[{i}]', query=True)
        
        if not target_alias or not target_alias.startswith('L_'):
            continue
        
        print(f"\nProcessing target: {target_alias} (index {i})")
        
        # Create R_ name
        r_target_name = 'R_' + target_alias[2:]
        
        # Check if R_ target already exists
        existing_aliases = cmds.aliasAttr(blendshape_node, query=True) or []
        if r_target_name in existing_aliases:
            print(f"  WARNING: Target '{r_target_name}' already exists, skipping...")
            results['skipped_targets'].append(target_alias)
            continue
        
        # Mirror the target using Maya's built-in functionality
        print(f"  Mirroring target to '{r_target_name}'...")
        r_target_index = mirror_blendshape_target(
            blendshape_node, 
            i, 
            target_alias, 
            r_target_name, 
            mirror_axis
        )
        
        if r_target_index is None:
            print(f"  ERROR: Failed to mirror target '{target_alias}'")
            results['skipped_targets'].append(target_alias)
            continue
        
        results['mirrored_targets'].append({
            'left': target_alias,
            'right': r_target_name,
            'left_index': i,
            'right_index': r_target_index
        })
        
        print(f"  ✓ Successfully created mirrored target at index {r_target_index}")
        
        # Now handle driven key connections
        print(f"\n  Checking for driven key connections...")
        
        # Get connections to the left target
        left_attr = f'{blendshape_node}.{target_alias}'
        source_connections = cmds.listConnections(
            left_attr,
            source=True,
            destination=False,
            plugs=True,
            skipConversionNodes=True
        )
        
        if not source_connections:
            print(f"  No driven key connections found")
            continue
        
        for source_plug in source_connections:
            source_node = source_plug.split('.')[0]
            node_type = cmds.nodeType(source_node)
            
            # Check if it's an animCurve
            if not node_type.startswith('animCurve'):
                continue
            
            print(f"\n  Found animCurve: {source_node}")
            
            # Get the driver connection
            driver_connection = cmds.listConnections(
                f'{source_node}.input',
                source=True,
                destination=False,
                plugs=True,
                skipConversionNodes=True
            )
            
            if not driver_connection:
                print(f"    WARNING: No driver found for {source_node}, skipping...")
                results['skipped_connections'].append({
                    'anim_curve': source_node,
                    'reason': 'No driver connection'
                })
                continue
            
            driver_plug = driver_connection[0]
            driver_node = driver_plug.split('.')[0]
            driver_attr = driver_plug.split('.')[-1]
            
            print(f"    Driver: {driver_plug}")
            
            # Find R_ counterpart of driver
            if not driver_node.startswith('L_'):
                print(f"    WARNING: Driver '{driver_node}' doesn't start with L_, skipping...")
                results['skipped_connections'].append({
                    'anim_curve': source_node,
                    'driver': driver_plug,
                    'reason': 'Driver not L_ prefixed'
                })
                continue
            
            r_driver_node = 'R_' + driver_node[2:]
            
            if not cmds.objExists(r_driver_node):
                print(f"    WARNING: R_ driver '{r_driver_node}' does not exist, skipping...")
                results['skipped_connections'].append({
                    'anim_curve': source_node,
                    'driver': driver_plug,
                    'reason': f'R_ driver {r_driver_node} not found'
                })
                continue
            
            r_driver_plug = f'{r_driver_node}.{driver_attr}'
            
            # Verify the R_ driver attribute exists
            if not cmds.objExists(r_driver_plug):
                print(f"    WARNING: R_ driver attribute '{r_driver_plug}' does not exist, skipping...")
                results['skipped_connections'].append({
                    'anim_curve': source_node,
                    'driver': driver_plug,
                    'reason': f'Attribute {r_driver_plug} not found'
                })
                continue
            
            # Get the animCurve data
            print(f"    Extracting animCurve data...")
            curve_data = get_driven_key_data(source_node)
            
            # Create new animCurve name
            if source_node.startswith(blendshape_node):
                # e.g., blendShape1_L_Elbow_bend -> blendShape1_R_Elbow_bend
                parts = source_node.split('_', 2)  # Split on first two underscores
                if len(parts) >= 3 and parts[1] == 'L':
                    r_anim_name = f'{parts[0]}_R_{parts[2]}'
                else:
                    r_anim_name = source_node.replace('L_', 'R_')
            else:
                r_anim_name = source_node.replace('L_', 'R_')
            
            # Create mirrored animCurve
            print(f"    Creating mirrored animCurve: {r_anim_name}")
            r_anim_curve = recreate_anim_curve(curve_data, r_anim_name)
            
            # Connect R_ driver to animCurve input
            print(f"    Connecting: {r_driver_plug} -> {r_anim_curve}.input")
            cmds.connectAttr(r_driver_plug, f'{r_anim_curve}.input', force=True)
            
            # Connect animCurve output to R_ target
            r_target_attr = f'{blendshape_node}.{r_target_name}'
            print(f"    Connecting: {r_anim_curve}.output -> {r_target_attr}")
            cmds.connectAttr(f'{r_anim_curve}.output', r_target_attr, force=True)
            
            results['mirrored_connections'].append({
                'left_anim': source_node,
                'right_anim': r_anim_curve,
                'left_driver': driver_plug,
                'right_driver': r_driver_plug,
                'left_target': target_alias,
                'right_target': r_target_name
            })
            
            print(f"    ✓ Successfully mirrored driven key connection")
    
    # Print summary
    print(f"\n{'='*70}")
    print(f"MIRRORING SUMMARY")
    print(f"{'='*70}")
    print(f"Mirrored Targets: {len(results['mirrored_targets'])}")
    for item in results['mirrored_targets']:
        print(f"  {item['left']} -> {item['right']}")
    
    print(f"\nMirrored Connections: {len(results['mirrored_connections'])}")
    for item in results['mirrored_connections']:
        print(f"  {item['left_anim']} -> {item['right_anim']}")
        print(f"    Driver: {item['left_driver']} -> {item['right_driver']}")
    
    if results['skipped_targets']:
        print(f"\nSkipped Targets: {len(results['skipped_targets'])}")
        for target in results['skipped_targets']:
            print(f"  {target}")
    
    if results['skipped_connections']:
        print(f"\nSkipped Connections: {len(results['skipped_connections'])}")
        for item in results['skipped_connections']:
            print(f"  {item['anim_curve']}: {item['reason']}")
    
    print(f"{'='*70}\n")
    
    return results


# Example usage
if __name__ == "__main__":
    """
    Example usage - uncomment and modify as needed
    """
    
    # Mirror all L_ targets to R_ targets
    # mirror_blendshape_left_to_right('blendShape1')
    
    pass
