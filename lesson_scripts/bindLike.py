from maya import cmds

def bind_like(*args):
	'''
	Copy the skinning influence from one object to another.
	After the skinCluster is created and the target object is skinned, 
	this function will copy the skinweights from the source object to the target object.

	Args:
		source (str): The source object to copy skinweights from.
		target (str): The target object to copy skinweights to.
		skinCluster (str): The skinCluster node associated with the target object.
	'''

	sel = cmds.ls(selection=True)

	if len(sel) < 2:
		cmds.warning("Please select at least the source and target objects.")
		return

	source = sel[0]
	target = sel[1]

	# Find the source skinCluster node
	source_skin_clusters = cmds.ls(cmds.listHistory(source), type='skinCluster') or []
	if not source_skin_clusters:
		cmds.warning("No skinCluster found on the source object.")
		return

	source_skin_cluster = source_skin_clusters[0]

	# Find the source objects skinCluster influences
	skin_influences = cmds.skinCluster(source, query=True, influence=True)
	if not skin_influences:
		cmds.warning("No skinCluster influences found on the source object.")
		return

	# Select the target object and skin_influences and create a new skinCluster
	cmds.select([target] + skin_influences)
	skin_cluster = cmds.skinCluster(toSelectedBones=True)[0]

	# Copy the skin weights from the source object to the target object
	cmds.copySkinWeights(sourceSkin=source_skin_cluster, destinationSkin=skin_cluster, noMirror=True, surfaceAssociation='closestPoint', influenceAssociation='closestJoint')

	# Rename the skinCluster
	skin_cluster_name = cmds.rename(skin_cluster, f'{target}_SCLS')

	return skin_cluster_name