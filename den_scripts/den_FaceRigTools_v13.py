#
#  copyright 2017, 2023, Den Turner  -  all rights reserved
#
import sys; sys.dont_write_bytecode=True
import maya.cmds as cmds
import maya.mel as mel
import maya.api.OpenMaya as om
import importlib

import den_Utilities_v13 as denUt
importlib.reload(denUt)
print(denUt.__file__)



def den_makeFacePivs( side='L_', dpTime = 0.01 ):
    #--------------------- testing variables
    #side='L_'
    #dpTime=0.01
    #---------------------
    
    # -- makes face pivots that can then be re-positioned to match a particular character
    
    FacePivGrp = denUt.den_makeGrp( nodeName=side+'FacePiv_Grp', )
    HeadPivLoc = denUt.den_makeGrp( nodeName=side+'HeadPiv_Loc', )
    HeadPivLoc = cmds.parent( HeadPivLoc, 'Head_Jnt', relative=True)
    HeadPivLoc = cmds.parent( HeadPivLoc, FacePivGrp )
    JawPivLoc = denUt.den_makeGrp( nodeName=side+'JawPiv_Loc', )
    JawPivLoc = cmds.parent( JawPivLoc, 'Jaw_Jnt', relative=True)
    JawPivLoc = cmds.parent( JawPivLoc, FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'EyeLidT1_Piv', pos=(1.92, 171.89, 11.41), rot=(0,3,38), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidT2_Piv', pos=(2.53, 172.35, 11.62), rot=(-9,-15,26), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidT3_Piv', pos=(3.4, 172.54, 11.73), rot=(-11,4,-2), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidT4_Piv', pos=(4.16, 172.31, 11.45), rot=(-16,27,-28), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidT5_Piv', pos=(4.64, 172.03, 11.11), rot=(-22,42,-34), radius=0.1 )
    denUt.den_ColorShape(27)
    cmds.parent( side+'EyeLidT1_Piv', side+'EyeLidT2_Piv', side+'EyeLidT3_Piv', side+'EyeLidT4_Piv', side+'EyeLidT5_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'EyeLidB1_Piv', pos=(2.00, 171.77, 11.32), rot=(0,1,0), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidB2_Piv', pos=(2.61, 171.74, 11.44), rot=(17,-14,-9), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidB3_Piv', pos=(3.47, 171.63, 11.44), rot=(14,6,2), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidB4_Piv', pos=(4.16, 171.75, 11.23), rot=(23,27,17), radius=0.1 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'EyeLidB5_Piv', pos=(4.49, 171.89, 11.04), rot=(30,37,27), radius=0.1 )
    denUt.den_ColorShape(27)
    cmds.parent( side+'EyeLidB1_Piv', side+'EyeLidB2_Piv', side+'EyeLidB3_Piv', side+'EyeLidB4_Piv', side+'EyeLidB5_Piv', FacePivGrp )
    
    EyeCenterLoc = denUt.den_makeLoc( nodeName=side+'EyeCenter_Loc', pos=(3.358,172.112,9.931), rot=(8,0,2), radius=1 )
    EyeGuideBall = cmds.polySphere( name=side+'EyeGuide_Ball' )
    denUt.den_ColorShape(28)
    EyeGuideBallShape = cmds.listRelatives( EyeGuideBall, shapes=True )

    EyeGuideBallGeo = cmds.listConnections( EyeGuideBallShape, type='polySphere' )

    cmds.setAttr( EyeGuideBallGeo[0]+'.axis', 0,0,1 )
    cmds.setAttr( EyeGuideBallGeo[0]+'.radius', 1.0 )

    cmds.parent( side+'EyeGuide_Ball', EyeCenterLoc, relative=True )
    cmds.parent( EyeCenterLoc, FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'Brow1_Piv', pos=(1.3, 173.5, 13.2), rot=(-16,3,-3), radius=0.5 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'Brow2_Piv', pos=(2.7, 173.7, 12.9), rot=(-12,15,-7), radius=0.5 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'Brow3_Piv', pos=(4.1, 173.7, 12.4), rot=(-20,26,-13), radius=0.5 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'Brow4_Piv', pos=(5.3, 173.1, 11.4), rot=(-27,40,-21), radius=0.5 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'Brow5_Piv', pos=(5.8, 172.5, 10.6), rot=(-41,51,-34), radius=0.5 )
    denUt.den_ColorShape(25)
    cmds.parent( side+'Brow1_Piv', side+'Brow2_Piv', side+'Brow3_Piv', side+'Brow4_Piv', side+'Brow5_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'EyeSocketT1_Piv', pos=(1.39, 172.34, 11.78), rot=(33,-3,43), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketT2_Piv', pos=(2.42, 172.88, 11.90), rot=(47,-4,20), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketT3_Piv', pos=(3.53, 173.05, 11.95), rot=(41,11,-8), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketT4_Piv', pos=(4.57, 172.67, 11.49), rot=(19,30,-29), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketT5_Piv', pos=(5.13, 172.26, 10.95), rot=(2,45,-54), radius=0.2 )
    denUt.den_ColorShape(26)
    cmds.parent( side+'EyeSocketT1_Piv', side+'EyeSocketT2_Piv', side+'EyeSocketT3_Piv', side+'EyeSocketT4_Piv', side+'EyeSocketT5_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'EyeSocketB1_Piv', pos=(1.64, 171.12, 11.56), rot=(-2,21,-28), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketB2_Piv', pos=(2.46, 170.71, 11.34), rot=(3,10,-22), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketB3_Piv', pos=(3.44, 170.44, 11.23), rot=(13,13,-6), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketB4_Piv', pos=(4.35, 170.51, 10.94), rot=(18,27,14), radius=0.2 )
    denUt.den_ColorShape(26)
    denUt.den_makeLoc( nodeName=side+'EyeSocketB5_Piv', pos=(5.03, 170.97, 10.53), rot=(36,37,40), radius=0.2 )
    denUt.den_ColorShape(26)
    cmds.parent( side+'EyeSocketB1_Piv', side+'EyeSocketB2_Piv', side+'EyeSocketB3_Piv', side+'EyeSocketB4_Piv', side+'EyeSocketB5_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'CheekU1_Piv', pos=(1.52, 170.12, 12.23), rot=(-40,35,-33), radius=0.4 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'CheekU2_Piv', pos=(2.35, 169.62, 11.89), rot=(-23,18,-18), radius=0.4 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'CheekU3_Piv', pos=(3.31, 169.14, 11.60), rot=(-19,17,-16), radius=0.4 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'CheekU4_Piv', pos=(4.77, 168.71, 10.97), rot=(0,37,0), radius=0.4 )
    denUt.den_ColorShape(25)
    denUt.den_makeLoc( nodeName=side+'CheekU5_Piv', pos=(6.09, 169.89, 9.97), rot=(11,45,13), radius=0.4 )
    denUt.den_ColorShape(25)
    cmds.parent( side+'CheekU1_Piv', side+'CheekU2_Piv', side+'CheekU3_Piv', side+'CheekU4_Piv', side+'CheekU5_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'Cheek1_Piv', pos=(5.95, 167.20, 8.78), rot=(43,49,34), radius=0.5 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'Cheek2_Piv', pos=(5.65, 165.07, 8.42), rot=(33,51,26), radius=0.5 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'Cheek3_Piv', pos=(7.17, 166.50, 5.96), rot=(33,79,27), radius=0.5 )
    denUt.den_ColorShape(27)
    cmds.parent( side+'Cheek1_Piv', side+'Cheek2_Piv', side+'Cheek3_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'Nose1_Piv', pos=(0.81, 170.69, 12.84), rot=(-42,40,-31), radius=0.3 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'Nose2_Piv', pos=(0.82, 169.69, 13.41), rot=(-43,40,-32), radius=0.3 )
    denUt.den_ColorShape(27)
    denUt.den_makeLoc( nodeName=side+'Nose3_Piv', pos=(0.97, 168.44, 14.29), rot=(-34,38,-22), radius=0.3 )
    denUt.den_ColorShape(27)
    cmds.parent( side+'Nose1_Piv', side+'Nose2_Piv', side+'Nose3_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'Nostril1_Piv', pos=(1.76, 167.98, 13.31), rot=(-53,46,-54), radius=0.4 )
    denUt.den_ColorShape(28)
    cmds.parent( side+'Nostril1_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'MouthT1_Piv', pos=(2.85, 168.25, 11.85), rot=(27,16,49), radius=0.4 )
    denUt.den_ColorShape(29)
    denUt.den_makeLoc( nodeName=side+'MouthT2_Piv', pos=(3.73, 167.37, 11.35), rot=(27,16,49), radius=0.4 )
    denUt.den_ColorShape(29)
    denUt.den_makeLoc( nodeName=side+'MouthT3_Piv', pos=(4.36, 165.76, 10.46), rot=(39,31,43), radius=0.4 )
    denUt.den_ColorShape(29)
    denUt.den_makeLoc( nodeName=side+'MouthCorner_Piv', pos=(4.31, 164.36, 10.11), rot=(24,46,17), radius=0.4 )
    denUt.den_ColorShape(29)
    denUt.den_makeLoc( nodeName=side+'MouthB1_Piv', pos=(0.87, 161.72, 12.52), rot=(0,13,4), radius=0.5 )
    denUt.den_ColorShape(29)
    denUt.den_makeLoc( nodeName=side+'MouthB2_Piv', pos=(2.21, 161.94, 11.75), rot=(11,35,20), radius=0.4 )
    denUt.den_ColorShape(29)
    denUt.den_makeLoc( nodeName=side+'MouthB3_Piv', pos=(3.64, 162.91, 10.58), rot=(41,26,48), radius=0.4 )
    denUt.den_ColorShape(29)
    cmds.parent( side+'Mouth*_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'LipT1_Piv', pos=(0.50, 165.19, 13.31), rot=(0,11,0), radius=0.2 )
    denUt.den_ColorShape(31)
    denUt.den_makeLoc( nodeName=side+'LipT2_Piv', pos=(1.53, 165.04, 12.73), rot=(-4,26,-9), radius=0.2 )
    denUt.den_ColorShape(31)
    denUt.den_makeLoc( nodeName=side+'LipT3_Piv', pos=(2.42, 164.63, 11.95), rot=(-5,40,-12), radius=0.2 )
    denUt.den_ColorShape(31)
    cmds.parent( side+'LipT1_Piv', side+'LipT2_Piv', side+'LipT3_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'LipB1_Piv', pos=(0.56, 163.38, 12.76), rot=(2,12,0), radius=0.2 )
    denUt.den_ColorShape(31)
    denUt.den_makeLoc( nodeName=side+'LipB2_Piv', pos=(1.62, 163.65, 12.33), rot=(4,33,0), radius=0.2 )
    denUt.den_ColorShape(31)
    denUt.den_makeLoc( nodeName=side+'LipB3_Piv', pos=(2.32, 164.04, 11.69), rot=(17,45,17), radius=0.2 )
    denUt.den_ColorShape(31)
    cmds.parent( side+'LipB1_Piv', side+'LipB2_Piv', side+'LipB3_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'LipCorner1_Piv', pos=(3.12, 164.21, 11.29), rot=(2,39,3), radius=0.3 )
    denUt.den_ColorShape(31)
    cmds.parent( side+'LipCorner1_Piv', FacePivGrp )
    
    denUt.den_makeLoc( nodeName=side+'LipTN1_Piv', pos=(0.74, 166.08, 13.05), rot=(-5,7,-5), radius=0.3 )
    denUt.den_ColorShape(30)
    denUt.den_makeLoc( nodeName=side+'LipTN2_Piv', pos=(2.08, 165.73, 12.26), rot=(-23,30,-25), radius=0.3 )
    denUt.den_ColorShape(30)
    cmds.parent( side+'LipTN1_Piv', side+'LipTN2_Piv', FacePivGrp )
    
    if side == 'R_':
        cmds.setAttr( FacePivGrp+'.scaleX', -1 )
    
    return FacePivGrp



#----------------------------------------------------------------------------------------
def den_makeFacePoser( side='L_', dpTime = 0.01 ):
    #--------------------- testing variables
    #side='R_'
    #---------------------
    
    sideColor = 6
    if side == 'R_':
        
        cmds.setAttr( 'R_FacePiv_Grp.scaleX', 1 )
        sideColor = 13
    
    
    
    # - make group to hold the Face Pose rig
    FacePivGrp = cmds.ls( side+'FacePiv_Grp', long=True )[0]
    # - duplicates the pivots to act as zero nulls for the Face Pose controls
    FaceMirrorGrp = cmds.duplicate( FacePivGrp, name=side+'FacePoserMirror_Grp' )[0]
    cmds.setAttr( FaceMirrorGrp+'.visibility', 1 )
    # - hide the eyeball guide geometry
    BallHide = FaceMirrorGrp+'|'+side+'EyeCenter_Loc|'+side+'EyeGuide_Ball'
    cmds.setAttr( BallHide+'.visibility', 0 )
    # - make group to hold stuff without transforms and put mirror group under it
    FacePoserGrp = cmds.group( empty=True, name=side+'FacePoser_Grp' )
    FaceMirrorGrp = cmds.parent( FaceMirrorGrp, FacePoserGrp )[0]
    # - raname the duplicated _Piv nodes to _PoserZero
    cmds.select( FaceMirrorGrp, hierarchy=True )
    melcmds = 'searchReplaceNames "_Piv" "_PoserZero" "selected"'
    mel.eval(melcmds)
    
    
    # - make the Face Pose controls
    for PoserZero in cmds.ls( side+'*_PoserZero' ):
        PoserName = PoserZero.replace('PoserZero', 'Poser')
        radius = cmds.getAttr( PoserZero+'Shape.localScaleX' ) # get scale value from pivot
        colour = cmds.getAttr( PoserZero+'Shape.overrideColor' ) # get colour value from pivot
        Poser = denUt.den_MakeBall(nodeName=PoserName,pos=(0,0,radius*2),radius=radius*0.5,doT=True)
        denUt.den_ColorShape(colour)
        Poser = cmds.parent( Poser, PoserZero, relative=True )
        print( PoserZero, PoserName, colour )
    # - make the SpaceINs
    HeadSpaceIN = denUt.den_makeLoc( nodeName=side+'FacePoserHeadSpace_IN' )
    HeadSpaceIN = cmds.parent( HeadSpaceIN, FaceMirrorGrp )
    JawSpaceIN = denUt.den_makeLoc( nodeName=side+'FacePoserJawSpace_IN' )
    JawSpaceIN = cmds.parent( JawSpaceIN, FaceMirrorGrp )
    # - rename Jaw Loc to be JawHinge Anim and make 3 duplicates
    JawHingeAnim = cmds.rename( FaceMirrorGrp+'|'+side+'JawPiv_Loc', side+'JawHinge_Anim' )
    JawHingeRest = cmds.duplicate( JawHingeAnim, name=side+'JawHinge_Rest' )
    JawHingeUpFloat = cmds.duplicate( JawHingeAnim, name=side+'JawHinge_UpFloat' )
    JawHingeDnFloat = cmds.duplicate( JawHingeAnim, name=side+'JawHinge_DnFloat' )
    # - parent the 4 jaw pivots 
    JawHingeRest = cmds.parent( JawHingeRest, HeadSpaceIN )
    JawHingeAnim = cmds.parent( JawHingeAnim, JawSpaceIN )
    JawHingeUpFloat = cmds.parent( JawHingeUpFloat, HeadSpaceIN )
    JawHingeDnFloat = cmds.parent( JawHingeDnFloat, JawSpaceIN )
    # - make the UpFloat and the DnFloat split between the Rest and Anim Jaw
    UpFloatCon = cmds.parentConstraint( JawHingeAnim, JawHingeRest, JawHingeUpFloat )
    DnFloatCon = cmds.parentConstraint( JawHingeAnim, JawHingeRest, JawHingeDnFloat )
    
    EyeCenterLoc = cmds.parent( FaceMirrorGrp+'|'+side+'EyeCenter_Loc', HeadSpaceIN )
    
    denUt.den_DiagPause( seconds=dpTime ) # quick refresh to let scene re-evaluate
    
    
    PoserNodes = cmds.ls( FaceMirrorGrp+'|*|*_Poser' )
    print( PoserNodes )
    for PoserNode in PoserNodes:
        doEyeHinge = False
        JawHingeBlendWeights = (1,0,0,0)# (Rest,Anim,UpFloat,DnFloat)
        if 'EyeLid' in PoserNode:
            doEyeHinge = True
        if 'Cheek' in PoserNode:
            JawHingeBlendWeights = (1,0.5,0,0)
        if 'CheekU' in PoserNode:
            JawHingeBlendWeights = (1,0.1,0,0)
        if 'MouthT' in PoserNode:
            JawHingeBlendWeights = (1,0.2,0.2,0)
        if 'MouthCorner' in PoserNode:
            JawHingeBlendWeights = (0,0,1,1)
        if 'MouthB' in PoserNode:
            JawHingeBlendWeights = (0,1,0,1)
        if 'LipT' in PoserNode:
            JawHingeBlendWeights = (0,0,1,0)
        if 'LipB' in PoserNode:
            JawHingeBlendWeights = (0,0,0,1)
        if 'LipTN' in PoserNode:
            JawHingeBlendWeights = (1,0,0.5,0)
        if 'LipCorner' in PoserNode:
            JawHingeBlendWeights = (0,0,1,1)
        if 'Nostril' in PoserNode:
            JawHingeBlendWeights = (1,0,0.1,0)
        PoserParent = cmds.listRelatives( PoserNode, parent=True )
        radius = cmds.getAttr( PoserParent[0]+'Shape.localScaleX' )
        PoserNodeRoot = PoserNode.replace( '_Poser', '')
        FaceBindJointName = PoserNodeRoot+'_FaceJnt'
        PosePlaneName = PoserNodeRoot+'_Plane'
        print( FaceBindJointName, PosePlaneName, radius )
        # - make bind joints for face
        cmds.select( PoserNode )
        FaceBindJoint = cmds.joint( name=FaceBindJointName, radius=radius )
        # - make a single 1x1 polygon square that matches the size of the face pivot
        PosePlane = cmds.polyPlane( name=PosePlaneName, axis=(0,0,1), sx=1, sy=1, w=radius, h=radius, createUVs=2 )
        cmds.parent( PosePlaneName, PoserNode, relative=True )
        cmds.parent( PoserParent, HeadSpaceIN )
        # - make a jaw hinge node to recieve blended constraint wieghts from the 4 jaw hinges
        PoserNodeJawHinge = cmds.duplicate( JawHingeRest, name=PoserNode+'JH' )
        PoserParent = cmds.parent( PoserParent, PoserNodeJawHinge )[0]
        cmds.parentConstraint( JawHingeRest, PoserNodeJawHinge, w=JawHingeBlendWeights[0] )
        cmds.parentConstraint( JawHingeAnim, PoserNodeJawHinge, w=JawHingeBlendWeights[1] )
        cmds.parentConstraint( JawHingeUpFloat, PoserNodeJawHinge, w=JawHingeBlendWeights[2] )
        cmds.parentConstraint( JawHingeDnFloat, PoserNodeJawHinge, w=JawHingeBlendWeights[3] )
        cmds.select( None )
        if doEyeHinge:
            PoserHingeName = PoserNodeRoot+'_EyeHinge'
            PoserHinge = denUt.den_makeLoc( nodeName=PoserHingeName, radius=2 )
            PoserHinge = cmds.parent( PoserHinge, EyeCenterLoc, relative=True )[0]
            cmds.aimConstraint( PoserNode, PoserHinge, name=PoserHingeName+'_aimConstraint', aimVector=(0,0,1), worldUpType='objectrotation', worldUpObject=PoserNode )
            FaceBindJoint = cmds.parent( FaceBindJoint, PoserHinge )
        denUt.den_DiagPause( seconds=dpTime )
    
    
    hasAttr = cmds.attributeQuery( 'Lip_Close', node='Jaw_Ctrl', exists=True )
    print( hasAttr )
    
    if( hasAttr==False ):
        #cmds.deleteAttr( 'Jaw_Ctrl.Lip_Close' )
        #print( 'deleting existing Jaw_Ctrl.Lip_Close attr' )
        cmds.addAttr( 'Jaw_Ctrl', longName='Lip_Close', defaultValue=0.0, minValue=0.0, maxValue=1.0 )
    cmds.setAttr( 'Jaw_Ctrl.Lip_Close', lock=False, keyable=True )
    cmds.connectAttr( 'Jaw_Ctrl.Lip_Close', UpFloatCon[0]+'.'+side+'JawHinge_AnimW0' )
    cmds.connectAttr( 'Jaw_Ctrl.Lip_Close', DnFloatCon[0]+'.'+side+'JawHinge_RestW1' )
    
    PlaneNodes = cmds.ls( side+'*_Plane' )
    print( PlaneNodes )
    PoserPlanesLive = cmds.polyUnite( PlaneNodes, name=side+'PoserPlanesLive' )[0]
    PoserPlanesLive = cmds.parent( PoserPlanesLive, FacePoserGrp )
    print( PoserPlanesLive, FacePoserGrp )
    
    
    if side == 'R_':
        cmds.setAttr( FaceMirrorGrp+'.scaleX', -1 )
        cmds.setAttr( 'R_FacePiv_Grp.scaleX', -1 )
    
    
    
    # -- return the top level group node and SpaceINs, SpaceOUTs, BindJoints, CtrlsALL, GutsALL lists in order
    return FacePoserGrp, HeadSpaceIN, JawSpaceIN


#----------------------------------------------------------------------------------------
def den_makeFaceRig(side, dpTime = 0.01 ):
    #--------------------- testing variables
    #side = 'R_'
    #---------------------
    
    sideColor = 6
    
    if side == 'R_':
        
        cmds.setAttr( 'R_FacePiv_Grp.scaleX', 1 )
        cmds.setAttr( 'R_FacePoserMirror_Grp.scaleX', 1 )
        
        sideColor = 13
    
    
    # - make group to hold the Face Pose rig
    FacePivGrp = cmds.ls( side+'FacePiv_Grp', long=True )[0]
    # - duplicates the pivots to act as zero nulls for the Face Pose controls
    FaceMirrorGrp = cmds.duplicate( FacePivGrp, name=side+'FaceRigMirror_Grp' )[0]
    cmds.setAttr( FaceMirrorGrp+'.visibility', 1 )
    # - hide the eyeball guide geometry
    BallHide = FaceMirrorGrp+'|'+side+'EyeCenter_Loc|'+side+'EyeGuide_Ball'
    cmds.setAttr( BallHide+'.visibility', 0 )
    # - make group to hold stuff without transforms and put mirror group under it
    FaceRigGrp = cmds.group( empty=True, name=side+'FaceRig_Grp' )
    FaceMirrorGrp = cmds.parent( FaceMirrorGrp, FaceRigGrp )[0]
    # - raname the duplicated _Piv nodes to _PoserZero
    #FaceMirrorGrp = cmds.parent( FaceMirrorGrp, world=True )[0]
    cmds.select( FaceMirrorGrp, hierarchy=True )
    melcmds = 'searchReplaceNames "_Piv" "_CtrlZero" "selected"'
    mel.eval(melcmds)
    # - make the SpaceINs
    HeadSpaceIN = denUt.den_makeLoc( nodeName=side+'FaceRigHeadSpace_IN' )
    HeadSpaceIN = cmds.parent( HeadSpaceIN, FaceMirrorGrp )
    JawSpaceIN = denUt.den_makeLoc( nodeName=side+'FaceRigJawSpace_IN' )
    JawSpaceIN = cmds.parent( JawSpaceIN, FaceMirrorGrp )
    # - rename Jaw Loc to be JawHinge Anim and make 3 duplicates
    JawHingeAnim = cmds.rename( FaceMirrorGrp+'|'+side+'JawPiv_Loc', side+'JawHinge_Anim' )
    JawHingeRest = cmds.duplicate( JawHingeAnim, name=side+'JawHinge_Rest' )
    JawHingeRest = cmds.rename( JawHingeRest, side+'JawHinge_Rest' )
    JawHingeUpFloat = cmds.duplicate( JawHingeAnim, name=side+'JawHinge_UpFloat' )
    JawHingeUpFloat = cmds.rename( JawHingeUpFloat, side+'JawHinge_UpFloat' )
    JawHingeDnFloat = cmds.duplicate( JawHingeAnim, name=side+'JawHinge_DnFloat' )
    JawHingeDnFloat = cmds.rename( JawHingeDnFloat, side+'JawHinge_DnFloat' )
    # - parent the 4 jaw pivots 
    JawHingeRest = cmds.parent( JawHingeRest, HeadSpaceIN )
    JawHingeAnim = cmds.parent( JawHingeAnim, JawSpaceIN )
    JawHingeUpFloat = cmds.parent( JawHingeUpFloat, HeadSpaceIN )
    JawHingeDnFloat = cmds.parent( JawHingeDnFloat, JawSpaceIN )
    # - add a joint to use for skincluster on the squares to make them follow the 4 jaw parts ( Rest, Anim, UpFloat, DownFloat )
    cmds.select( JawHingeRest )
    FaceRigJawRestJoint = cmds.joint( name='FaceJawRest_jhJnt' )
    cmds.select( JawHingeAnim )
    FaceRigJawAnimJoint = cmds.joint( name='FaceJawAnim_jhJnt' )
    cmds.select( JawHingeUpFloat )
    FaceRigJawUpFloatJoint = cmds.joint( name='FaceJawUpFloat_jhJnt' )
    cmds.select( JawHingeDnFloat )
    FaceRigJawDnFloatJoint = cmds.joint( name='FaceJawDnFloat_jhJnt' )
    PlanesSkinJoints = [ FaceRigJawRestJoint, FaceRigJawAnimJoint, FaceRigJawUpFloatJoint, FaceRigJawDnFloatJoint ]
    # - make the UpFloat and the DnFloat split between the Rest and Anim Jaw
    UpFloatCon = cmds.parentConstraint( JawHingeAnim, JawHingeRest, JawHingeUpFloat )
    DnFloatCon = cmds.parentConstraint( JawHingeAnim, JawHingeRest, JawHingeDnFloat )
    
    EyeCenterLoc = cmds.parent( FaceMirrorGrp+'|'+side+'EyeCenter_Loc', HeadSpaceIN )
    
    denUt.den_DiagPause( seconds=dpTime ) # quick refresh to let scene re-evaluate
    
    # - make a duplicate of the PoserPlanesLive that will be used to drive the Face controls zero nulls
    PoserPlanesCtrlZero = cmds.duplicate( side+'PoserPlanesLive', name=side+'PoserPlanesCtrlZero' )
    PoserPlanesCtrlZero = cmds.parent( PoserPlanesCtrlZero, FaceRigGrp )
    cmds.delete( PoserPlanesCtrlZero, constructionHistory=True )
    cmds.select( PoserPlanesCtrlZero[0]+'Shape.f[*]' )
    cmds.polyEditUV(  scale=True, scaleU=0.05, scaleV=0.05 )# shrink the uv of each face so all the squares will fit in one uv tile without overlapping
    cmds.polyLayoutUV( ps=1 )# lay out the uv's so that each polygon square has its own unique values
    
    # - make a closestPointOnMesh node to use the position of an object to find the nearest face on the PoserPlanesCtrlZero polymesh
    cpomNode = cmds.createNode( 'closestPointOnMesh', name=side+'PoserPlane_Detector' )
    cmds.select( clear=True )
    # - connect the PoserPlanesCtrlZero polymesh to the closestPointOnMesh node
    cmds.connectAttr( PoserPlanesCtrlZero[0]+'Shape.outMesh', cpomNode+'.inMesh' )
    
    # - add a skincluster to the PoserPlanesCtrlZero polymesh so the squares can be made to follow the 4 jaw parts ( Rest, Anim, UpFloat, DownFloat )
    PlanesSkinClust = cmds.skinCluster( PoserPlanesCtrlZero, PlanesSkinJoints, tsb=True, name=PoserPlanesCtrlZero[0]+'_skinCluster' )[0]
    
    # - get a list of all the animation control zero nulls
    CtrlZeroNodes = cmds.ls( FaceMirrorGrp+'|*_CtrlZero' )
    #print CtrlZeroNodes
    
    for CtrlZeroNode in CtrlZeroNodes:
        # - get the radius and color from what was the pivot
        radius = cmds.getAttr( CtrlZeroNode+'Shape.localScaleX' )
        colorNum = cmds.getAttr( CtrlZeroNode+'Shape.overrideColor' )
        #FaceCtrlName = denUt.den_SplitAt(CtrlZeroNode,'_',2)[0]+'_Ctrl'
        FaceCtrlName = CtrlZeroNode.replace( '_CtrlZero', '_Ctrl' )
        FaceCtrl = denUt.den_MakeBall( nodeName=FaceCtrlName, radius=radius )
        denUt.den_ColorShape(colorNum)
        FaceCtrl = cmds.parent( FaceCtrl, CtrlZeroNode, relative=True )[0]
        # - connect the zero null position to the closestPointOnMesh node, grab the resulting face value into a variable, then disconnect
        cmds.connectAttr( CtrlZeroNode+'.translate', cpomNode+'.inPosition')
        faceIndex = cmds.getAttr( cpomNode+".closestFaceIndex")
        cmds.disconnectAttr( CtrlZeroNode+'.translate', cpomNode + '.inPosition')
        # - select the face detected by the closestPointOnMesh node, then add the zero null to the selection, then constrain the zero null to the face
        cmds.select( PoserPlanesCtrlZero[0]+'Shape.f['+str(faceIndex)+']' )
        cmds.select( CtrlZeroNode, add=True )
        cmds.pointOnPolyConstraint( maintainOffset=True )
        # get parent constraint weights for the 4 jaw parts from Poser Rig
        JawRestW = cmds.getAttr( denUt.den_SplitAt(CtrlZeroNode,'_',2)[0]+'_PoserJH_parentConstraint1.'+side+'JawHinge_RestW0' )
        JawAnimW = cmds.getAttr( denUt.den_SplitAt(CtrlZeroNode,'_',2)[0]+'_PoserJH_parentConstraint1.'+side+'JawHinge_AnimW1' )
        JawUpFloatW = cmds.getAttr( denUt.den_SplitAt(CtrlZeroNode,'_',2)[0]+'_PoserJH_parentConstraint1.'+side+'JawHinge_UpFloatW2' )
        JawDnFloatW = cmds.getAttr( denUt.den_SplitAt(CtrlZeroNode,'_',2)[0]+'_PoserJH_parentConstraint1.'+side+'JawHinge_DnFloatW3' )
        # - set the cluster weights of the face to match the constraint weights
        cmds.skinPercent( PlanesSkinClust, PoserPlanesCtrlZero[0]+'Shape.f['+str(faceIndex)+']', transformValue=[('FaceJawRest_jhJnt', JawRestW), ('FaceJawAnim_jhJnt', JawAnimW), ('FaceJawUpFloat_jhJnt', JawUpFloatW), ('FaceJawDnFloat_jhJnt', JawDnFloatW)] )
        cmds.skinPercent( PlanesSkinClust, PoserPlanesCtrlZero[0]+'Shape.f['+str(faceIndex)+']', normalize=True )
        
        if 'EyeLid' in CtrlZeroNode:
            CtrlZeroHingeName = denUt.den_SplitAt(CtrlZeroNode,'_',2)[0]+'_EyeHinge'
            CtrlZeroHinge = denUt.den_makeLoc( nodeName=CtrlZeroHingeName, radius=2 )
            CtrlZeroHinge = cmds.parent( CtrlZeroHinge, EyeCenterLoc, relative=True )[0]
            cmds.aimConstraint( FaceCtrl, CtrlZeroHinge, name=CtrlZeroHingeName+'_aimConstraint', aimVector=(0,0,1), worldUpType='objectrotation', worldUpObject=FaceCtrl )
    
    cmds.connectAttr( 'Jaw_Ctrl.Lip_Close', UpFloatCon[0]+'.'+side+'JawHinge_AnimW0' )
    cmds.connectAttr( 'Jaw_Ctrl.Lip_Close', DnFloatCon[0]+'.'+side+'JawHinge_RestW1' )
    
    if side == 'R_':
        cmds.setAttr( FaceMirrorGrp+'.scaleX', -1 )
        cmds.setAttr( 'R_FacePiv_Grp.scaleX', -1 )
        cmds.setAttr( 'R_FacePoserMirror_Grp.scaleX', -1 )
    
    # -- return the top level group node and SpaceINs, SpaceOUTs, BindJoints, CtrlsALL, GutsALL lists in order
    return FaceRigGrp, HeadSpaceIN, JawSpaceIN



def den_makePoserPlanesGeoLib( side='L_', ActionUnits=[1,2,4], dpTime = 0.01 ):
    #--------------------- testing variables
    #side = 'L_'
    #ActionUnits = [1,2,4]
    #---------------------
    
    PoserPlanesLibGrp = denUt.den_makeGrp( nodeName=side+'PoserPlanesLib_Grp', )
    for ActionUnit in ActionUnits:
        auStr = str(ActionUnit)
        auStrPad = str(ActionUnit).rjust(2,'0')
        
        print( ActionUnit, auStrPad )
        cmds.currentTime( ActionUnit*10 )
        auGeo = cmds.duplicate( side+'PoserPlanesLive', name=side+'AU'+auStrPad )
        cmds.parent( auGeo, PoserPlanesLibGrp )
    cmds.currentTime( 1 )


def den_makePoserPlanesGeoLib_v02( side='L_', ActionFrames=[10,20,40], ActionNames=['InBrowRaise','OutBrowRaise','BrowLower'], dpTime = 0.01 ):
    #--------------------- testing variables
    #side = 'L_'
    #ActionFrames = [1,2,4]
    #ActionNames=['InBrowRaise','OutBrowRaise','BrowLower']
    #---------------------
    
    PoserPlanesLibGrp = denUt.den_makeGrp( nodeName=side+'PoserPlanesLib_Grp', )
    for i, ActionFrame in enumerate(ActionFrames):
        #auStr = str(ActionUnit)
        #auStrPad = str(ActionUnit).rjust(2,'0')
        
        #print( ActionUnit, auStrPad )
        cmds.currentTime( ActionFrame )
        auGeo = cmds.duplicate( side+'PoserPlanesLive', name=side+ActionNames[i] )
        cmds.parent( auGeo, PoserPlanesLibGrp )
    cmds.currentTime( 1 )



def den_makePlanesShapeLib_v02( side='L_', ActionFrames=[10,20,40], ActionNames=['InBrowRaise','OutBrowRaise','BrowLower'], dpTime = 0.01 ):
    #--------------------- testing variables
    #side = 'L_'
    #ActionUnits = [1,2,4]
    #---------------------
    
    Targets = cmds.ls( side+'PoserPlanesLib_Grp|*' )
    print( Targets )
    cmds.select( clear=True )
    for Target in Targets:
        cmds.select( Target, add=True )
    cmds.select( side+'PoserPlanesCtrlZero', add=True )
    BlendShape = cmds.blendShape( at=True, o='local' )
    BlendShape = cmds.rename( BlendShape, side+'PoserPlanes_blendShape' )
    print( BlendShape )
    # get a list of all the target shapes in the blendShape node
    Shapes = cmds.blendShape( BlendShape, q=True, t=True )
    print( Shapes )
    # set a key at frame 1 with all the shapes at 0.0
    cmds.currentTime( 1 )
    for Shape in Shapes:
        cmds.setKeyframe ( BlendShape+'.'+Shape )
    # go through and key each shape Action Unit at the appropriate frame
    for i, ActionFrame in enumerate(ActionFrames):
        #auStr = str(ActionFrame)
        #auStrPad = str(ActionFrame).rjust(2,'0')
        auShape = side+ActionNames[i]
        print( ActionFrame, ActionNames[i] )
        cmds.currentTime( ActionFrame )
        for Shape in Shapes:
            cmds.setAttr ( BlendShape+'.'+Shape, 0.0 )
            cmds.setKeyframe ( BlendShape+'.'+Shape )
        cmds.setAttr ( BlendShape+'.'+auShape, 1.0 )
        cmds.setKeyframe ( BlendShape+'.'+auShape )
        
    cmds.currentTime( 1 )


def den_makePlanesShapeLib( side='L_', ActionUnits=[1,2,4], dpTime = 0.01 ):
    #--------------------- testing variables
    #side = 'L_'
    #ActionUnits = [1,2,4]
    #---------------------
    
    Targets = cmds.ls( side+'PoserPlanesLib_Grp|*' )
    print( Targets )
    cmds.select( clear=True )
    for Target in Targets:
        cmds.select( Target, add=True )
    cmds.select( side+'PoserPlanesCtrlZero', add=True )
    BlendShape = cmds.blendShape()
    BlendShape = cmds.rename( BlendShape, side+'PoserPlanes_blendShape' )
    print( BlendShape )
    # get a list of all the target shapes in the blendShape node
    Shapes = cmds.blendShape( BlendShape, q=True, t=True )
    print( Shapes )
    # set a key at frame 1 with all the shapes at 0.0
    cmds.currentTime( 1 )
    for Shape in Shapes:
        cmds.setKeyframe ( BlendShape+'.'+Shape )
    # go through and key each shape Action Unit at the appropriate frame
    for ActionUnit in ActionUnits:
        auStr = str(ActionUnit)
        auStrPad = str(ActionUnit).rjust(2,'0')
        auShape = side+'AU'+auStrPad
        print( ActionUnit, auStrPad )
        cmds.currentTime( ActionUnit*10 )
        for Shape in Shapes:
            cmds.setAttr ( BlendShape+'.'+Shape, 0.0 )
            cmds.setKeyframe ( BlendShape+'.'+Shape )
        cmds.setAttr ( BlendShape+'.'+side+'AU'+auStrPad, 1.0 )
        cmds.setKeyframe ( BlendShape+'.'+side+'AU'+auStrPad )
        
    cmds.currentTime( 1 )


def den_moveFaceJointsToAnim( side='L_', dpTime = 0.01 ):
    #--------------------- testing variables
    #side='L_'
    #---------------------
    
    FacePoserGrp = side+'FacePoser_Grp|'+side+'FacePoserMirror_Grp'
    FaceRigGrp = side+'FaceRig_Grp|'+side+'FaceRigMirror_Grp'
    print( FacePoserGrp, FaceRigGrp )
    FaceBindJoints = cmds.ls( FacePoserGrp, dag=True, ap=True, type='joint' )
    for FaceBindJoint in FaceBindJoints:
        #print FaceBindJoint
        FaceCtrlName = denUt.den_SplitAt(FaceBindJoint,'_',2)[0]+'_Ctrl'
        FacePoserName = denUt.den_SplitAt(FaceBindJoint,'_',2)[0]+'_Poser'
        EyeLidHingeName = denUt.den_SplitAt(FaceBindJoint,'_',2)[0]+'_EyeHinge'
        if 'EyeLid' in FaceBindJoint:
            print( FaceBindJoint, 'is Eyelid' )
            cmds.parent( FaceBindJoint, FaceRigGrp+'|'+side+'FaceRigHeadSpace_IN|'+side+'EyeCenter_Loc|'+EyeLidHingeName )
        else:
            print( FaceBindJoint )
            cmds.parent( FaceBindJoint, FaceCtrlName )



def den_moveFaceJointsToPoser( side='L_', dpTime = 0.01 ):
    #--------------------- testing variables
    #side='L_'
    #---------------------
    FacePoserGrp = side+'FacePoser_Grp|'+side+'FacePoserMirror_Grp'
    FaceRigGrp = side+'FaceRig_Grp|'+side+'FaceRigMirror_Grp'
    FaceBindJoints = cmds.ls( FaceRigGrp, dag=True, ap=True, type='joint' )
    for FaceBindJoint in FaceBindJoints:
        if '_FaceJnt' in FaceBindJoint:
            #print FaceBindJoint
            FaceCtrlName = denUt.den_SplitAt(FaceBindJoint,'_',2)[0]+'_Ctrl'
            FacePoserName = denUt.den_SplitAt(FaceBindJoint,'_',2)[0]+'_Poser'
            EyeLidHingeName = denUt.den_SplitAt(FaceBindJoint,'_',2)[0]+'_EyeHinge'
            if 'EyeLid' in FaceBindJoint:
                print( FaceBindJoint, 'is Eyelid' )
                cmds.parent( FaceBindJoint, FacePoserGrp+'|'+side+'FacePoserHeadSpace_IN|'+side+'EyeCenter_Loc|'+EyeLidHingeName )
            else:
                print( FaceBindJoint )
                cmds.parent( FaceBindJoint, FacePoserName )



