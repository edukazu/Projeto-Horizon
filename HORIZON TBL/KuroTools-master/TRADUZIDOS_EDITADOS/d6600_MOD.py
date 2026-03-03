from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d6600",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_01_0022",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_01_0024",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_AROUND_R",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_NO",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_PLAY_BTL_WAIT_ADD",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.19999998807907104), FLOAT(0.04999999701976776), INT(2)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SETARM",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SHOW",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CROSS_FADE",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.25)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EFFECT_PLAY_ATTACH",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EFFECT_PLAY_CHR",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKHATE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKKURI",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_PA",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_BEGIN",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_END_BTL",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_23_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_23_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_00_BACKSTEP",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_00_JUMP",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_00_MONS_ATK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_24_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MapJump",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GM_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "GM_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "Init",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LPST_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch_3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MP_SPOT_078",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OBJECT_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OpenDoor00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_FACE",
	input_args  = [UNDEF(0xa)],
	output_args = ['#E_0#M_0#B_0'],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_LOOK_CHR",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_SETARM",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_ERASE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_LOAD",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "QST221_09_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QST221_09_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QST221_10_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QST221_10_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QST221_11_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QST221_11_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "REINIT_MAPOBJ_GROUP_LOAD",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "REINIT_MAPOBJ_GROUP_NOLOAD",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "STOPPER_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "STOPPER_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ST_Out_Culvert",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_PLAY",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "avoice_play",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "begin_async",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_start",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_eye",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_fov",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_set_calc_mode",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_stop",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_create_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_face",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_jump_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_dir",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_dynamic_bone",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_blend_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_blend_type",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_frame_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_weight",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_display_name",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_joint_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_look_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_move_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_rim_power",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_specular",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_stealth",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_add_craft",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_update",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_play",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-2), INT(0), FLOAT(0.0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_transform_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_stop",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "end_async",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_entry_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_set_que",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_skip_enable",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_in",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_out",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_wait_capture",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_set_shard_search_chr_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_shard_search_end",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_unlock_timely_words",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_entry_jump",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_event_box_set_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_get_event_box_index",
	input_args  = [UNDEF(0xa)],
	output_args = [''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_group_reset_noload",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_group_set_noload",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_load_mons_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_reset_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_wait_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_heal_obj",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_lookpoint_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_wait_delay_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mapjump_open",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_auto",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_is_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_separate",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_scale",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "rand",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_set_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_set_radial",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_blur_level",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_camera_look",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_chr",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_game_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_battle_bgmset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_se_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_voice_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_se",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_chr_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(300), INT(540), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_map_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(840), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_name_visual_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_f",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x256bc
    set_current_function("flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions flag

    Command("Cmd_system_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x256ce
    set_current_function("set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_flag

    Command("Cmd_system_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x256e4
    set_current_function("wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait

    Command("Cmd_system_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x256fa
    set_current_function("wait_f")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_f

    Command("Cmd_system_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25710
    set_current_function("chr_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pos

    Command("Cmd_characters_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2573a
    set_current_function("chr_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rot

    Command("Cmd_characters_01", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2575f
    set_current_function("chr_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_flag

    Command("Cmd_characters_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2577a
    set_current_function("chr_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_flag

    Command("Cmd_characters_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25795
    set_current_function("chr_look_dir")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_dir

    Command("Cmd_characters_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x257ba
    set_current_function("chr_look_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_chr

    Command("Cmd_characters_05", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x257da
    set_current_function("chr_look_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_pos

    Command("Cmd_characters_06", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25804
    set_current_function("chr_look_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_reset

    Command("Cmd_characters_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2581f
    set_current_function("chr_move_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to

    Command("Cmd_characters_09", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25853
    set_current_function("chr_wait_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_move

    Command("Cmd_characters_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25869
    set_current_function("chr_stop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_move

    Command("Cmd_characters_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25884
    set_current_function("chr_set_move_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_easing

    Command("Cmd_characters_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x258a4
    set_current_function("chr_turn_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to

    Command("Cmd_characters_0E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x258ce
    set_current_function("chr_turn_to_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_chr

    Command("Cmd_characters_0F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x258f8
    set_current_function("chr_wait_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_turn

    Command("Cmd_characters_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2590e
    set_current_function("chr_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_color

    Command("Cmd_characters_14", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25942
    set_current_function("chr_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_alpha

    Command("Cmd_characters_15", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25967
    set_current_function("chr_set_specular")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_specular

    Command("Cmd_characters_16", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x259a0
    set_current_function("chr_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_play_animeclip

    Command("Cmd_characters_17", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x259ca
    set_current_function("chr_stop_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_animeclip

    Command("Cmd_characters_18", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x259ea
    set_current_function("chr_wait_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip_frame

    Command("Cmd_characters_1A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25a0a
    set_current_function("chr_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_speed

    Command("Cmd_characters_1B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25a2a
    set_current_function("camera_lookat")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat

    Command("Cmd_camera_00", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25a59
    set_current_function("camera_eye")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_eye

    Command("Cmd_camera_01", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25a88
    set_current_function("camera_rotate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate

    Command("Cmd_camera_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25ab7
    set_current_function("camera_distance")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_distance

    Command("Cmd_camera_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25adc
    set_current_function("camera_fov")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_fov

    Command("Cmd_camera_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b01
    set_current_function("camera_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_wait

    Command("Cmd_camera_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b1c
    set_current_function("camera_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_stop

    Command("Cmd_camera_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b32
    set_current_function("fade_in")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_in

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b57
    set_current_function("fade_out")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_out

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b7c
    set_current_function("fade_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_wait

    Command("Cmd_unknown_1_event_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b92
    set_current_function("mes_message_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_message_close

    Command("Cmd_text_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25bad
    set_current_function("wait_prompt")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions wait_prompt

    Command("Cmd_text_01", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25bba
    set_current_function("sound_set_voice_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_voice_volume

    Command("Cmd_sound_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25bda
    set_current_function("sound_play_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se

    Command("Cmd_sound_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c13
    set_current_function("sound_stop_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_se

    Command("Cmd_sound_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c2e
    set_current_function("sound_set_se_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_se_volume

    Command("Cmd_sound_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c4e
    set_current_function("begin_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions begin_async

    Command("Cmd_system_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c64
    set_current_function("end_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

#Instructions end_async

    Command("Cmd_system_11", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c71
    set_current_function("set_game_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_game_speed

    Command("Cmd_system_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c96
    set_current_function("rand")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions rand

    Command("Cmd_system_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25cad
    set_current_function("map_load_npc_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_npc_table

    Command("Cmd_map_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25cc3
    set_current_function("map_load_mons_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_mons_table

    Command("Cmd_map_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25cd9
    set_current_function("map_event_box_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_event_box_set_enable

    Command("Cmd_map_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25cf4
    set_current_function("map_obj_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_play_animeclip

    Command("Cmd_map_15", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25d1e
    set_current_function("map_obj_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_wait_animeclip

    Command("Cmd_map_16", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25d39
    set_current_function("map_obj_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(35), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_flag

    Command("Cmd_map_23", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25d54
    set_current_function("map_obj_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(36), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_reset_flag

    Command("Cmd_map_24", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25d6f
    set_current_function("map_get_event_box_index")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(103), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_get_event_box_index

    Command("Cmd_map_67", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25d81
    set_current_function("map_entry_jump")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_entry_jump

    Command("Cmd_map_2C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25d97
    set_current_function("map_group_reset_noload")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(48), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_group_reset_noload

    Command("Cmd_map_30", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25dad
    set_current_function("map_group_set_noload")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(49), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_group_set_noload

    Command("Cmd_map_31", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25dc3
    set_current_function("map_set_heal_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(52), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_heal_obj

    Command("Cmd_map_34", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25de8
    set_current_function("map_set_lookpoint_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_lookpoint_enable

    Command("Cmd_map_48", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25e03
    set_current_function("map_wait_delay_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(80), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_wait_delay_load

    Command("Cmd_map_50", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25e1e
    set_current_function("chr_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create

    Command("Cmd_characters_1C", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25e43
    set_current_function("chr_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame

    Command("Cmd_characters_27", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25e63
    set_current_function("chr_set_animeclip_frame_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(41), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame_ratio

    Command("Cmd_characters_29", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25e83
    set_current_function("chr_set_animeclip_blend_type")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(45), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_blend_type

    Command("Cmd_characters_2D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25ea3
    set_current_function("chr_set_animeclip_blend_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_blend_easing

    Command("Cmd_characters_2C", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25ec3
    set_current_function("chr_set_animeclip_weight")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(105), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_weight

    Command("Cmd_characters_69", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25ee8
    set_current_function("chr_set_look_ik_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_look_ik_influence

    Command("Cmd_characters_41", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25f08
    set_current_function("chr_stop_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(69), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_turn

    Command("Cmd_characters_45", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25f1e
    set_current_function("chr_face")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_face

    Command("Cmd_characters_5E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25f39
    set_current_function("chr_reset_dynamic_bone")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(97), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_dynamic_bone

    Command("Cmd_characters_61", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25f59
    set_current_function("chr_set_rim_power")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rim_power

    Command("Cmd_characters_6A", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25f88
    set_current_function("chr_set_stealth")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stealth

    Command("Cmd_characters_6B", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25fad
    set_current_function("chr_jump_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(113), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_jump_to

    Command("Cmd_characters_71", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25fe6
    set_current_function("chr_set_display_name")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(120), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_display_name

    Command("Cmd_characters_78", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26001
    set_current_function("chr_update")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(128), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_update

    Command("Cmd_characters_80", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26017
    set_current_function("chr_create_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create_joint_controller

    Command("Cmd_characters_81", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26032
    set_current_function("chr_set_joint_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(132), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_rot

    Command("Cmd_characters_84", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2606b
    set_current_function("chr_show_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(137), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_show_emotion

    Command("Cmd_characters_89", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2609f
    set_current_function("EMO_PA")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x260de
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2611d
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2615c
    set_current_function("chr_is_exist")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_is_exist

    Command("Cmd_characters_97", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2616e
    set_current_function("chr_status_add_craft")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_add_craft

    Command("Cmd_battlestatus_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26185
    set_current_function("party_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_join

    Command("Cmd_party_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x261a5
    set_current_function("party_separate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_separate

    Command("Cmd_party_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x261c0
    set_current_function("party_is_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_join

    Command("Cmd_party_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x261d7
    set_current_function("camera_set_calc_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_set_calc_mode

    Command("Cmd_camera_0E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x261f2
    set_current_function("camera_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_vibrate

    Command("Cmd_camera_17", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26230
    set_current_function("btl_start")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_start

    Command("Cmd_btl_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26250
    set_current_function("GM_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventBegin', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions GM_BEGIN

    CallFunctionFromAnotherScript("system", "OnGeneralEventBegin", [INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26274
    set_current_function("GM_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventEnd', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions GM_END

    CallFunctionFromAnotherScript("system", "OnGeneralEventEnd", [INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26298
    set_current_function("ST_PLAY")
    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = ['', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.StopperPlay', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ST_PLAY

    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("map_get_event_box_index", [''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunctionFromAnotherScript("system", "StopperPlay", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("VAR_3"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x262e8
    set_current_function("EVENT_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_BEGIN

    CallFunctionFromAnotherScript("system", "OnEventBegin", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26307
    set_current_function("EVENT_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd2', UNDEF(0x0)],
    )

#Instructions EVENT_END

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunctionFromAnotherScript("system", "OnEventEnd2", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2632e
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_END_BTL

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunction("btl_start", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    CallFunctionFromAnotherScript("system", "OnEventEndBattleStart", [])
    CallFunction("event_set_que", [LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2638f
    set_current_function("EVENT_FINALIZE")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventFinalize', UNDEF(0x0)],
    )

#Instructions EVENT_FINALIZE

    CallFunctionFromAnotherScript("system", "OnEventFinalize", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x263a7
    set_current_function("EVENT_NEXT")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventNext', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_NEXT

    CallFunctionFromAnotherScript("system", "OnEventNext", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x263cb
    set_current_function("STOPPER_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnStopperBegin', UNDEF(0x0)],
    )

#Instructions STOPPER_BEGIN

    CallFunctionFromAnotherScript("system", "OnStopperBegin", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x263e3
    set_current_function("STOPPER_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnStopperEnd', UNDEF(0x0)],
    )

#Instructions STOPPER_END

    CallFunctionFromAnotherScript("system", "OnStopperEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x263fb
    set_current_function("event_skip_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

#Instructions event_skip_enable

    Command("Cmd_event_1A", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26408
    set_current_function("event_entry_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_entry_chr

    Command("Cmd_event_1D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26428
    set_current_function("event_set_que")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_set_que

    Command("Cmd_event_28", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26443
    set_current_function("fade_wait_capture")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions fade_wait_capture

    Command("Cmd_unknown_1_event_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26450
    set_current_function("mes_subtitle_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_subtitle_close_wait

    Command("Cmd_text_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26466
    set_current_function("mes_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_close_wait

    Command("Cmd_text_09", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2647c
    set_current_function("mes_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_coordinate

    Command("Cmd_text_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x264a1
    set_current_function("mes_set_auto")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_auto

    Command("Cmd_text_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x264b7
    set_current_function("effect_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_load

    Command("Cmd_unknown_5_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x264dc
    set_current_function("effect_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_play

    Command("Cmd_unknown_5_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2650b
    set_current_function("effect_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_stop

    Command("Cmd_unknown_5_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26530
    set_current_function("effect_set_transform_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform_chr

    Command("Cmd_unknown_5_05", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26587
    set_current_function("effect_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_chr

    Command("Cmd_unknown_5_07", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x265de
    set_current_function("effect_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_alpha

    Command("Cmd_unknown_5_14", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26608
    set_current_function("sound_stop_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_bgm

    Command("Cmd_sound_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26623
    set_current_function("sound_play_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice

    Command("Cmd_sound_20", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26657
    set_current_function("sound_play_battle_bgmset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(42), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_battle_bgmset

    Command("Cmd_sound_2A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2667c
    set_current_function("SOUND_PLAY_BGM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'sound.PlayBGM', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SOUND_PLAY_BGM

    Command("Cmd_system_03", [INT(65535), LoadVar("PARAM_0"), 'sound.PlayBGM', LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x266bc
    set_current_function("portrait_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create

    Command("Cmd_portraits_00", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x266f0
    set_current_function("portrait_show")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_show

    Command("Cmd_portraits_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26706
    set_current_function("portrait_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_alpha

    Command("Cmd_portraits_05", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2672b
    set_current_function("portrait_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_pos

    Command("Cmd_portraits_07", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26755
    set_current_function("portrait_set_scale")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_scale

    Command("Cmd_portraits_08", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2677f
    set_current_function("screen_blur_set_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_camera

    Command("Cmd_unknown_8_01", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x267bd
    set_current_function("screen_blur_set_radial")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_radial

    Command("Cmd_unknown_8_02", [LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_15", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26819
    set_current_function("screen_dof_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_enable

    Command("Cmd_unknown_8_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2682f
    set_current_function("screen_dof_set_blur_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_blur_level

    Command("Cmd_unknown_8_06", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2684f
    set_current_function("screen_dof_set_focus_camera_look")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_camera_look

    Command("Cmd_unknown_8_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2686a
    set_current_function("screen_dof_set_focus_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_chr

    Command("Cmd_unknown_8_08", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x268a3
    set_current_function("screen_dof_set_focus_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_pos

    Command("Cmd_unknown_8_09", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x268cd
    set_current_function("screen_dof_set_focus_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_range

    Command("Cmd_unknown_8_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x268f2
    set_current_function("avoice_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions avoice_play

    Command("Cmd_activevoice_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26909
    set_current_function("mapjump_open")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mapjump_open

    Command("Cmd_mapjump_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26924
    set_current_function("ui_chr_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_chr_name_visual

    Command("Cmd_ui_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2694e
    set_current_function("ui_name_visual_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_name_visual_wait

    Command("Cmd_ui_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26964
    set_current_function("ui_map_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_map_name_visual

    Command("Cmd_ui_02", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26989
    set_current_function("game_set_shard_search_chr_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_set_shard_search_chr_color

    Command("Cmd_achievements_08", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x269c2
    set_current_function("game_shard_search_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(51), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_shard_search_end

    Command("Cmd_Auto_Fix_28_51", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x269d8
    set_current_function("game_unlock_timely_words")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(42), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_unlock_timely_words

    Command("Cmd_Auto_Fix_28_42", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x269ee
    set_current_function("CROSS_FADE")
    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CROSS_FADE

    CallFunction("fade_in", [LoadVar("PARAM_0"), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26a2e
    set_current_function("DOF_ON")
    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_0", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_1")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26adc
    set_current_function("CHR_HEAD_YES")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headyes', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_YES

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headyes', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26b12
    set_current_function("CHR_HEAD_NO")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headno', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_NO

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headno', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26b48
    set_current_function("CHR_HEAD_AROUND_R")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_look_dir_AroundR', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_AROUND_R

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_look_dir_AroundR', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26b7e
    set_current_function("PARTY_LOOK_CHR")
    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_LOOK_CHR

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_2", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(0))))
    CallFunction("chr_look_chr", [INT(0), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_2")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_3", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(15))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(15), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_3")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_4", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(1))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(1), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_5", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(2))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(2), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_6", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(3))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(3), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_7", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(6))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(6), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_8", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(4))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(4), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_9", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(10))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(10), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_10", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(5))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(5), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_11", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(11))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(11), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_12", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(9))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(9), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_13", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(8))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(8), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_14", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(63))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(63), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_15", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(62))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(62), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_16", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(107))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(107), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_17", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(12))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(12), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_18", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(13))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(13), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_19", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(7))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(7), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_20", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(14))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(14), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_21", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(112))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(112), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_22", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(159))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(159), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_23", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(17))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(17), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_24", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(18))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(18), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_25", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(19))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(19), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_26", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(149))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(149), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_27", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(20))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(20), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_28", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(22))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(22), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_29", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(21))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(21), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_30", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(169))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(169), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_31", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(151))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(151), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_32", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(152))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(152), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_33", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(23))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(23), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_33")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_34", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(24))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(24), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_34")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_35", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(173))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(173), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_35")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_36", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(183))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(183), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_36")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_37", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(121))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(121), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_37")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27c9d
    set_current_function("CHR_SETARM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(101), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(101), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(100), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(100), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(110), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(110), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(103), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(103), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(113), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(113), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(125), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(125), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(158), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(158), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniHamakiSmokeEff', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_SETARM

    JumpWhenFalse("Loc_38", equal(LoadVar("PARAM_2"), INT(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_38")

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_2"), INT(15)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_41")

    JumpWhenFalse("Loc_42", equal(LoadVar("PARAM_2"), INT(2)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_2"), INT(3)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("PARAM_2"), INT(6)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("PARAM_2"), INT(10)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("PARAM_2"), INT(5)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("PARAM_2"), INT(11)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("PARAM_2"), INT(9)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("PARAM_2"), INT(8)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_50")

    JumpWhenFalse("Loc_51", equal(LoadVar("PARAM_2"), INT(63)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_51")

    JumpWhenFalse("Loc_52", equal(LoadVar("PARAM_2"), INT(62)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_52")

    JumpWhenFalse("Loc_53", equal(LoadVar("PARAM_2"), INT(107)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_53")

    JumpWhenFalse("Loc_54", equal(LoadVar("PARAM_2"), INT(12)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_54")

    JumpWhenFalse("Loc_55", equal(LoadVar("PARAM_2"), INT(13)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_55")

    JumpWhenFalse("Loc_56", equal(LoadVar("PARAM_2"), INT(7)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_56")

    JumpWhenFalse("Loc_57", equal(LoadVar("PARAM_2"), INT(14)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_57")

    JumpWhenFalse("Loc_58", equal(LoadVar("PARAM_2"), INT(101)))
    Command("SetAnimation", [INT(101), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(101), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_58")

    JumpWhenFalse("Loc_59", equal(LoadVar("PARAM_2"), INT(100)))
    Command("SetAnimation", [INT(100), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(100), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_59")

    JumpWhenFalse("Loc_60", equal(LoadVar("PARAM_2"), INT(110)))
    Command("SetAnimation", [INT(110), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(110), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_60")

    JumpWhenFalse("Loc_61", equal(LoadVar("PARAM_2"), INT(103)))
    Command("SetAnimation", [INT(103), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(103), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_61")

    JumpWhenFalse("Loc_62", equal(LoadVar("PARAM_2"), INT(113)))
    Command("SetAnimation", [INT(113), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(113), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_62")

    JumpWhenFalse("Loc_63", equal(LoadVar("PARAM_2"), INT(124)))
    Command("SetAnimation", [INT(124), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(124), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_63")

    JumpWhenFalse("Loc_64", equal(LoadVar("PARAM_2"), INT(125)))
    Command("SetAnimation", [INT(125), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(125), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_64")

    JumpWhenFalse("Loc_65", equal(LoadVar("PARAM_2"), INT(112)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_65")

    JumpWhenFalse("Loc_66", equal(LoadVar("PARAM_2"), INT(17)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_66")

    JumpWhenFalse("Loc_67", equal(LoadVar("PARAM_2"), INT(18)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_67")

    JumpWhenFalse("Loc_68", equal(LoadVar("PARAM_2"), INT(19)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("PARAM_2"), INT(158)))
    Command("SetAnimation", [INT(158), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(158), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_69")

    JumpWhenFalse("Loc_70", equal(LoadVar("PARAM_2"), INT(159)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_70")

    JumpWhenFalse("Loc_71", equal(LoadVar("PARAM_2"), INT(149)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_71")

    JumpWhenFalse("Loc_72", equal(LoadVar("PARAM_2"), INT(151)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_72")

    JumpWhenFalse("Loc_73", equal(LoadVar("PARAM_2"), INT(152)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_73")

    JumpWhenFalse("Loc_74", equal(LoadVar("PARAM_2"), INT(153)))
    Command("SetAnimation", [INT(153), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(153), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_74")

    JumpWhenFalse("Loc_75", equal(LoadVar("PARAM_2"), INT(104)))
    Command("SetAnimation", [INT(104), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(104), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(104), INT(2), 'AniHamakiSmokeEff', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_75")

    JumpWhenFalse("Loc_76", equal(LoadVar("PARAM_2"), INT(20)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_76")

    JumpWhenFalse("Loc_77", equal(LoadVar("PARAM_2"), INT(22)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_77")

    JumpWhenFalse("Loc_78", equal(LoadVar("PARAM_2"), INT(21)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_78")

    JumpWhenFalse("Loc_79", equal(LoadVar("PARAM_2"), INT(23)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_79")

    JumpWhenFalse("Loc_80", equal(LoadVar("PARAM_2"), INT(24)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_39')

    Label("Loc_80")

    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniEvBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_39")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28c26
    set_current_function("PARTY_SETARM")
    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(108), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(108), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_SETARM

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_81", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_81")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_82", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_82")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_83", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_83")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_84", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_84")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_85", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_85")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_86", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_86")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_87", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_87")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_88", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_88")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_89", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_89")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_90", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_90")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_91", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_91")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_92", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_92")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_93", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_93")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_94", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_94")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_95", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_95")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_96", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_96")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_97", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_97")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_98", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_98")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_99", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_99")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_100", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_100")

    CallFunction("party_is_join", [INT(108), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(108)])
    JumpWhenFalse("Loc_101", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(108), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(108), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_101")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_102", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_102")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_103", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_103")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_104", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_104")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_105", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_105")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_106", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_106")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_107", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_107")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_108", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_108")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_109", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_109")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_110", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_110")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_111", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_111")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_112", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_112")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_113", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_113")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x29cb1
    set_current_function("PARTY_FACE")
    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_FACE

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_114", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(0), LoadVar("PARAM_0")])

    Label("Loc_114")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_115", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(15), LoadVar("PARAM_0")])

    Label("Loc_115")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_116", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(1), LoadVar("PARAM_0")])

    Label("Loc_116")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_117", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(2), LoadVar("PARAM_0")])

    Label("Loc_117")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_118", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(3), LoadVar("PARAM_0")])

    Label("Loc_118")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_119", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(6), LoadVar("PARAM_0")])

    Label("Loc_119")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_120", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(4), LoadVar("PARAM_0")])

    Label("Loc_120")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_121", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(10), LoadVar("PARAM_0")])

    Label("Loc_121")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_122", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(5), LoadVar("PARAM_0")])

    Label("Loc_122")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_123", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(11), LoadVar("PARAM_0")])

    Label("Loc_123")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_124", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(9), LoadVar("PARAM_0")])

    Label("Loc_124")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_125", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(8), LoadVar("PARAM_0")])

    Label("Loc_125")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_126", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(63), LoadVar("PARAM_0")])

    Label("Loc_126")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_127", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(62), LoadVar("PARAM_0")])

    Label("Loc_127")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_128", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(107), LoadVar("PARAM_0")])

    Label("Loc_128")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_129", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(12), LoadVar("PARAM_0")])

    Label("Loc_129")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_130", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(13), LoadVar("PARAM_0")])

    Label("Loc_130")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_131", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(7), LoadVar("PARAM_0")])

    Label("Loc_131")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_132", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(14), LoadVar("PARAM_0")])

    Label("Loc_132")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_133", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(112), LoadVar("PARAM_0")])

    Label("Loc_133")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_134", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(159), LoadVar("PARAM_0")])

    Label("Loc_134")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_135", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(17), LoadVar("PARAM_0")])

    Label("Loc_135")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_136", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(18), LoadVar("PARAM_0")])

    Label("Loc_136")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_137", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(19), LoadVar("PARAM_0")])

    Label("Loc_137")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_138", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(149), LoadVar("PARAM_0")])

    Label("Loc_138")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_139", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(151), LoadVar("PARAM_0")])

    Label("Loc_139")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_140", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(152), LoadVar("PARAM_0")])

    Label("Loc_140")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_141", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(20), LoadVar("PARAM_0")])

    Label("Loc_141")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_142", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(22), LoadVar("PARAM_0")])

    Label("Loc_142")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_143", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(21), LoadVar("PARAM_0")])

    Label("Loc_143")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_144", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(169), LoadVar("PARAM_0")])

    Label("Loc_144")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_145", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(23), LoadVar("PARAM_0")])

    Label("Loc_145")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_146", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(24), LoadVar("PARAM_0")])

    Label("Loc_146")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_147", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(173), LoadVar("PARAM_0")])

    Label("Loc_147")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_148", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(183), LoadVar("PARAM_0")])

    Label("Loc_148")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_149", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(121), LoadVar("PARAM_0")])

    Label("Loc_149")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a88c
    set_current_function("CHR_SHOW")
    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_SHOW

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a8cb
    set_current_function("CHR_ERASE")
    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_ERASE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a90a
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a94c
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_SHOW

    CallFunction("portrait_set_pos", [LoadVar("PARAM_3"), INT(1024), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [LoadVar("PARAM_3")])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(1.0), LoadVar("PARAM_2"), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_1"), INT(0), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), INT(1), INT(1), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2aa37
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2aa67
    set_current_function("REINIT_MAPOBJ_GROUP_LOAD")
    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_LOAD

    CallFunction("map_group_reset_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2aa86
    set_current_function("REINIT_MAPOBJ_GROUP_NOLOAD")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_NOLOAD

    CallFunction("map_group_set_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2aaa5
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions EFFECT_PLAY_ATTACH

    CallFunction("effect_play", [LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), INT(0), LoadVar("PARAM_2"), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("PARAM_15"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_1"), or1(INT(3), INT(256))])
    AssignVar("VAR_16", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ab3c
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EFFECT_PLAY_CHR

    CallFunction("effect_play", [LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), INT(0), LoadVar("PARAM_2"), INT(-1)])
    CallFunction("effect_set_transform_chr", [LoadVar("PARAM_15"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_16", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2abcb
    set_current_function("CHR_PLAY_BTL_WAIT_ADD")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'btl_wait_add', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_PLAY_BTL_WAIT_ADD

    CallFunction("chr_play_animeclip", [LoadVar("PARAM_3"), 'btl_wait_add', LoadVar("PARAM_2"), INT(1), LoadVar("PARAM_0")])
    CallFunction("chr_set_animeclip_weight", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_2"), LoadVar("PARAM_0")])
    CallFunction("chr_set_animeclip_blend_type", [LoadVar("PARAM_3"), INT(14), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ac42
    set_current_function("Init")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d6600', UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d6600', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_d6600'])
    CallFunction("map_load_mons_table", ['t_mon_d6600'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ac75
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2808), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(2808), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2809), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(1), INT(2808), INT(0)])
    CallFunction("set_flag", [INT(2808)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(1), INT(2809), INT(0)])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_150", isfalse(LoadResult(0)))

    Label("Loc_150")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ad2b
    set_current_function("LPST_setting")
    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_151", LoadResult(0))

    Label("Loc_151")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ad50
    set_current_function("OBJECT_setting")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = ['EV01_23_00', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = ['EV01_24_00', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_A', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_B', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_C', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'lock1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32086), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['EV01_23_00', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32086), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['EV01_24_00', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2600), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_A', UNDEF(0x0), 'on_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0), 'open_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_B', UNDEF(0x0), 'on_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_C', UNDEF(0x0), 'on_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), INT(16777216), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = ['EV01_23_00', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = ['EV01_24_00', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_A', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_B', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_C', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'lock1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32086), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['EV01_23_00', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(32086), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['EV01_24_00', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2600), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_A', UNDEF(0x0), 'on_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0), 'open_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_B', UNDEF(0x0), 'on_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_C', UNDEF(0x0), 'on_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), INT(16777216), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['EV01_23_00'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['EV01_24_00'])
    CallFunction("map_obj_play_animeclip", ['d66_swt_A', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_bridge_A', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_reset_flag", ['d66_gim_bridge_c1', INT(512)])
    CallFunction("map_obj_reset_flag", ['d66_gim_bridge_c2', INT(512)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_1', INT(1)])
    CallFunction("map_obj_play_animeclip", ['d66_swt_B', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_reset_flag", ['d66_gim_light_off_B', INT(1024)])
    CallFunction("map_obj_set_flag", ['d66_gim_light_on_B', INT(1024)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_2', INT(1)])
    CallFunction("map_obj_play_animeclip", ['d66_swt_C', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_reset_flag", ['d66_gim_light_off_C', INT(1024)])
    CallFunction("map_obj_set_flag", ['d66_gim_light_on_C', INT(1024)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_3', INT(1)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_dor00', 'lock1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_152", LoadResult(0))
    CallFunction("flag", [INT(32083)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32086)])
    JumpWhenFalse("Loc_153", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['EV01_23_00'])

    Label("Loc_153")

    CallFunction("flag", [INT(32083)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32086)])
    JumpWhenFalse("Loc_154", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['EV01_24_00'])

    Label("Loc_154")

    CallFunction("flag", [INT(2600)])
    JumpWhenFalse("Loc_155", LoadResult(0))
    CallFunction("map_obj_play_animeclip", ['d66_swt_A', 'on_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_bridge_A', 'open_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['d66_gim_bridge_c1', INT(512)])
    CallFunction("map_obj_set_flag", ['d66_gim_bridge_c2', INT(512)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_1', INT(0)])

    Label("Loc_155")

    CallFunction("flag", [INT(2601)])
    JumpWhenFalse("Loc_156", LoadResult(0))
    CallFunction("map_obj_play_animeclip", ['d66_swt_B', 'on_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['d66_gim_light_off_B', INT(1024)])
    CallFunction("map_obj_reset_flag", ['d66_gim_light_on_B', INT(1024)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_2', INT(0)])

    Label("Loc_156")

    CallFunction("flag", [INT(2602)])
    JumpWhenFalse("Loc_157", LoadResult(0))
    CallFunction("map_obj_play_animeclip", ['d66_swt_C', 'on_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['d66_gim_light_off_C', INT(1024)])
    CallFunction("map_obj_reset_flag", ['d66_gim_light_on_C', INT(1024)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_3', INT(0)])

    Label("Loc_157")

    CallFunction("flag", [INT(2601)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(2602)])
    JumpWhenFalse("Loc_152", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("map_obj_play_animeclip", ['d66_gim_dor00', 'wait1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_reset_flag", ['d66_gim_dor00', INT(16777216)])

    Label("Loc_152")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2b27e
    set_current_function("EV_01_23_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(249), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(67.16799926757812), UNDEF(0x0), FLOAT(72.59100341796875), UNDEF(0x0), FLOAT(-92.98599243164062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-30.154998779296875), UNDEF(0x0), FLOAT(148.7139892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.65899658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_1_32', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0316', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon0317', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-19.85699462890625), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-5.711999893188477), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-18.800994873046875), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-4.830999374389648), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-21.85699462890625), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-20.468994140625), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-2.9579992294311523), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-18.423995971679688), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-3.6059999465942383), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-19.445999145507812), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-3.994999885559082), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-21.46599578857422), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-3.680999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.811996459960938), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-4.9739990234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(68.44497680664062), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.16299438476562), UNDEF(0x0), FLOAT(288.294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(64.08200073242188), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-82.98397827148438), UNDEF(0x0), FLOAT(345.510986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.863998413085938), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36600), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-18.569000244140625), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-22.0), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-20.61199951171875), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-18.566993713378906), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-19.58899688720703), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-21.607994079589844), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.954994201660156), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.847999572753906), UNDEF(0x0), FLOAT(53.3699951171875), UNDEF(0x0), FLOAT(-7.761999130249023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.77099609375), UNDEF(0x0), FLOAT(54.00299072265625), UNDEF(0x0), FLOAT(-5.496999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.613998413085938), UNDEF(0x0), FLOAT(54.072998046875), UNDEF(0x0), FLOAT(-8.959999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(84.31097412109375), UNDEF(0x0), FLOAT(52.96598815917969), UNDEF(0x0), FLOAT(-214.1729736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(46.253997802734375), UNDEF(0x0), FLOAT(46.91499328613281), UNDEF(0x0), FLOAT(-233.44000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.38600158691406), UNDEF(0x0), FLOAT(45.670989990234375), UNDEF(0x0), FLOAT(-192.3079833984375), UNDEF(0x0), INT(7), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-11.196998596191406), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-16.680999755859375), UNDEF(0x0), FLOAT(132.22900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.071998596191406), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-16.143997192382812), UNDEF(0x0), FLOAT(127.39599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-12.187999725341797), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-17.165000915527344), UNDEF(0x0), FLOAT(121.35800170898438), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-9.733997344970703), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-13.377998352050781), UNDEF(0x0), FLOAT(133.595947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-10.50899887084961), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-14.976997375488281), UNDEF(0x0), FLOAT(126.41299438476562), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-10.891998291015625), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-14.022998809814453), UNDEF(0x0), FLOAT(132.75897216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-9.341999053955078), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-14.341999053955078), UNDEF(0x0), FLOAT(126.56597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-11.868999481201172), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-15.243000030517578), UNDEF(0x0), FLOAT(129.8509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'pvis_d6600', UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.705997467041016), UNDEF(0x0), FLOAT(53.545989990234375), UNDEF(0x0), FLOAT(-16.249000549316406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.98699951171875), UNDEF(0x0), FLOAT(54.88800048828125), UNDEF(0x0), FLOAT(-13.159000396728516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.181999206542969), UNDEF(0x0), FLOAT(53.97698974609375), UNDEF(0x0), FLOAT(-16.947998046875), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(49.1619873046875), UNDEF(0x0), FLOAT(41.0889892578125), UNDEF(0x0), FLOAT(-57.26399230957031), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0><KR>', UNDEF(0x0), 'Holy cow! Has this place been underneath our feet', UNDEF(0x0), INT(10), UNDEF(0x0), 'this whole time?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[9]#M_2#B_0><K>', UNDEF(0x0), 'Not even the guild was aware of its existence.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B[3]><K>', UNDEF(0x0), "If I were to wager a guess, I'd say this derelict", UNDEF(0x0), INT(10), UNDEF(0x0), 'structure has been neglected for 10—no, 20 years.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.55099868774414), UNDEF(0x0), FLOAT(53.5), UNDEF(0x0), FLOAT(-16.807998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.302999496459961), UNDEF(0x0), FLOAT(-86.45700073242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6089997291564941), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'Leave it to the kingpin to know what even the Bracer', UNDEF(0x0), INT(10), UNDEF(0x0), "Guild doesn't.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'I figured she at least had some connections of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'shady-as-hell variety, but damn.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.2139892578125), UNDEF(0x0), FLOAT(41.31599426269531), UNDEF(0x0), FLOAT(-83.93197631835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.393997192382812), UNDEF(0x0), FLOAT(139.46795654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.54598999023438), UNDEF(0x0), FLOAT(41.313995361328125), UNDEF(0x0), FLOAT(-83.64700317382812), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(70.38299560546875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-86.6309814453125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(41562), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Take a gander up ahead. Monsters of that ilk are', UNDEF(0x0), INT(10), UNDEF(0x0), 'scarcely seen in this day and age.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0><KR>', UNDEF(0x0), "It doesn't look like they're spirits, so I'm guessing", UNDEF(0x0), INT(10), UNDEF(0x0), "they're mostly just normal monsters?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0><KR>', UNDEF(0x0), "<KR>More than likely. Or at least, that's what I'd like", UNDEF(0x0), INT(10), UNDEF(0x0), 'to believe.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.834999084472656), UNDEF(0x0), FLOAT(53.40998840332031), UNDEF(0x0), FLOAT(-13.980998992919922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.663000106811523), UNDEF(0x0), FLOAT(79.26300048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3569998741149902), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-10.895000457763672), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-14.014999389648438), UNDEF(0x0), FLOAT(276.885986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousa', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.974998474121094), UNDEF(0x0), FLOAT(53.045989990234375), UNDEF(0x0), FLOAT(-13.281997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.67599868774414), UNDEF(0x0), FLOAT(53.53199768066406), UNDEF(0x0), FLOAT(-12.489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.96999740600586), UNDEF(0x0), FLOAT(53.28999328613281), UNDEF(0x0), FLOAT(-14.618999481201172), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlcom.ShardSearchEV', UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(265.3819580078125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(260.5489501953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(254.510986328125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(255.47198486328125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(259.56591796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(248.4429931640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(263.00390625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), "I'm detecting signs of people entering and leaving this", UNDEF(0x0), INT(10), UNDEF(0x0), 'place. Some of the footprints are old, while others are', UNDEF(0x0), INT(10), UNDEF(0x0), 'relatively new.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.191997528076172), UNDEF(0x0), FLOAT(53.56999206542969), UNDEF(0x0), FLOAT(-16.685997009277344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.316999435424805), UNDEF(0x0), FLOAT(128.156005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.812999963760376), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Not sure if we'll find any of the missing people here,", UNDEF(0x0), INT(10), UNDEF(0x0), 'but we might as well see where those tracks lead.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(80), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Considering what we went up against in the outskirts', UNDEF(0x0), INT(10), UNDEF(0x0), "this morning, we'll need to put those new shard", UNDEF(0x0), INT(10), UNDEF(0x0), 'tactics to good use.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'Tamaam!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Then let's be off.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_23_00

    CallFunction("EVENT_BEGIN", [INT(249)])
    CallFunction("camera_lookat", [FLOAT(67.16799926757812), FLOAT(72.59100341796875), FLOAT(-92.98599243164062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-30.154998779296875), FLOAT(148.7139892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.65899658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_1_32'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0316', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon0317', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(40501), INT(16)])
    CallFunction("chr_set_flag", [INT(40502), INT(16)])
    Command("SetAnimation", [INT(40502), INT(3), 'InitEffPlay'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-19.85699462890625), FLOAT(52.0), FLOAT(-5.711999893188477), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-18.800994873046875), FLOAT(52.0), FLOAT(-4.830999374389648), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-21.85699462890625), FLOAT(52.0), FLOAT(-5.511999130249023), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-20.468994140625), FLOAT(52.0), FLOAT(-2.9579992294311523), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-18.423995971679688), FLOAT(52.0), FLOAT(-3.6059999465942383), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-19.445999145507812), FLOAT(52.0), FLOAT(-3.994999885559082), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-21.46599578857422), FLOAT(52.0), FLOAT(-3.680999755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-20.811996459960938), FLOAT(52.0), FLOAT(-4.9739990234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(68.44497680664062), FLOAT(40.0), FLOAT(-89.16299438476562), FLOAT(288.294921875)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(64.08200073242188), FLOAT(40.0), FLOAT(-82.98397827148438), FLOAT(345.510986328125)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(19.863998413085938), FLOAT(3.5), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-20.0), FLOAT(52.0), subtract(FLOAT(-8.0), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-18.569000244140625), FLOAT(52.0), subtract(FLOAT(-7.804998397827148), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-22.0), FLOAT(52.0), subtract(FLOAT(-8.0), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-20.61199951171875), FLOAT(52.0), subtract(FLOAT(-5.745998382568359), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-18.566993713378906), FLOAT(52.0), subtract(FLOAT(-6.393999099731445), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-19.58899688720703), FLOAT(52.0), subtract(FLOAT(-6.482999801635742), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(-21.607994079589844), FLOAT(52.0), subtract(FLOAT(-6.068998336791992), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-20.954994201660156), FLOAT(52.0), subtract(FLOAT(-7.461999893188477), INT(1)), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_162"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_162")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_163"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_163")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_164"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_164")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_165"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_165")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_166"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_166")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_167"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_167")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_168"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_168")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_169"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_169")

    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-20.847999572753906), FLOAT(53.3699951171875), FLOAT(-7.761999130249023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-25.77099609375), FLOAT(54.00299072265625), FLOAT(-5.496999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.613998413085938), FLOAT(54.072998046875), FLOAT(-8.959999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(3), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(2), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(11), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(6), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(10), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_dir", [INT(4), INT(0), INT(-40), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(84.31097412109375), FLOAT(52.96598815917969), FLOAT(-214.1729736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(46.253997802734375), FLOAT(46.91499328613281), FLOAT(-233.44000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(58.38600158691406), FLOAT(45.670989990234375), FLOAT(-192.3079833984375), INT(7), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(0), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(3), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(2), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(11), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(5), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(6), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(10), INT(-10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(4), INT(-10), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-11.196998596191406), FLOAT(52.0), FLOAT(-16.680999755859375), FLOAT(132.22900390625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-10.071998596191406), FLOAT(52.0), FLOAT(-16.143997192382812), FLOAT(127.39599609375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-12.187999725341797), FLOAT(52.0), FLOAT(-17.165000915527344), FLOAT(121.35800170898438)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-9.733997344970703), FLOAT(52.0), FLOAT(-13.377998352050781), FLOAT(133.595947265625)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-10.50899887084961), FLOAT(52.0), FLOAT(-14.976997375488281), FLOAT(126.41299438476562)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-10.891998291015625), FLOAT(52.0), FLOAT(-14.022998809814453), FLOAT(132.75897216796875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-9.341999053955078), FLOAT(52.0), FLOAT(-14.341999053955078), FLOAT(126.56597900390625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-11.868999481201172), FLOAT(52.0), FLOAT(-15.243000030517578), FLOAT(129.8509521484375)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("ui_map_name_visual", [INT(1), 'pvis_d6600', INT(840), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-9.705997467041016), FLOAT(53.545989990234375), FLOAT(-16.249000549316406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-14.98699951171875), FLOAT(54.88800048828125), FLOAT(-13.159000396728516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-10.181999206542969), FLOAT(53.97698974609375), FLOAT(-16.947998046875), FLOAT(20.0), INT(2), INT(-1)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(49.1619873046875), FLOAT(41.0889892578125), FLOAT(-57.26399230957031), FLOAT(0.0), INT(3)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_AROUND_R", [INT(2), FLOAT(1.0), FLOAT(1.0), INT(-10), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(2), '<#L_0#G[2]#M_0#B_0><KR>', 'Caramba! Esse lugar esteve debaixo dos nossos pés', INT(10), 'esse tempo todo?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11), '<#E[9]#M_2#B_0><K>', 'Nem mesmo a guilda sabia de sua existência.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B[3]><K>', 'Se eu tivesse que chutar, diria que essa estrutura', INT(10), 'abandonada foi negligenciada por 10... não, 20 anos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.55099868774414), FLOAT(53.5), FLOAT(-16.807998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.302999496459961), FLOAT(-86.45700073242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6089997291564941), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', 'Tinha que ser a chefe para saber o que nem mesmo a Guilda', INT(10), 'Bracer sabe.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyote', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(3), '<#E_8#M_0#B_0>', 'Imaginei que ela pelo menos tivesse umas conexões', INT(10), 'bem suspeitas, mas caramba.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(65.2139892578125), FLOAT(41.31599426269531), FLOAT(-83.93197631835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.393997192382812), FLOAT(139.46795654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.54598999023438), FLOAT(41.313995361328125), FLOAT(-83.64700317382812), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40501), FLOAT(70.38299560546875), FLOAT(40.0), FLOAT(-86.6309814453125), FLOAT(1.0), INT(1), INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', FLOAT(0.5), INT(41562), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0><K>', 'Dá uma olhada lá na frente. Monstros desse tipo são', INT(10), 'raramente vistos hoje em dia.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(3), INT(65535), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0><KR>', 'Não parecem ser espíritos, então imagino que', INT(10), 'sejam apenas monstros normais?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0><KR>', '<KR>Muito provavelmente. Ou pelo menos, ', INT(10), 'é nisso que eu gostaria de acreditar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-10.834999084472656), FLOAT(53.40998840332031), FLOAT(-13.980998992919922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.663000106811523), FLOAT(79.26300048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3569998741149902), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-10.895000457763672), FLOAT(52.0), FLOAT(-14.014999389648438), FLOAT(276.885986328125)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneSousa', INT(-1), INT(1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("wait", [FLOAT(2.5)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneSousaEnd', INT(-1), INT(1), INT(64)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.974998474121094), FLOAT(53.045989990234375), FLOAT(-13.281997680664062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-10.67599868774414), FLOAT(53.53199768066406), FLOAT(-12.489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.96999740600586), FLOAT(53.28999328613281), FLOAT(-14.618999481201172), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("btlcom", "ShardSearchEV", [INT(6), INT(0), FLOAT(-1.0)])
    CallFunction("game_set_shard_search_chr_color", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(0), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(3), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(2), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(10), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(4), INT(-10), INT(-30), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(265.3819580078125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(260.5489501953125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(254.510986328125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(255.47198486328125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(259.56591796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(248.4429931640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(263.00390625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0><KR>', 'Estou detectando sinais de pessoas entrando e saindo deste', INT(10), 'lugar. Algumas das pegadas são antigas, ', INT(10), 'enquanto outras são relativamente novas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.191997528076172), FLOAT(53.56999206542969), FLOAT(-16.685997009277344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.316999435424805), FLOAT(128.156005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.812999963760376), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("CHR_ERASE", [INT(40502)])
    CallFunction("game_shard_search_end", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Não sei se encontraremos alguma das pessoas desaparecidas aqui,', INT(10), 'mas podemos muito bem ver aonde esses rastros levam.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(80), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Considerando o que enfrentamos nos arredores', INT(10), 'hoje de manhã, precisaremos usar bem aquelas novas', INT(10), 'táticas de shard.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0><KR>', 'Entendido!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0><K>', 'Então vamos nessa.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2d624
    set_current_function("EV_01_23_00_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[3]#M[2]#B_0><K>', UNDEF(0x0), "(An underground culvert... There's bound to be", UNDEF(0x0), INT(10), UNDEF(0x0), 'danger waiting for us down here.)', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M[2]#B_0><K>', UNDEF(0x0), "(Now's the time to show how much I've learned!)", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Feri can now use the S-Craft', UNDEF(0x0), INT(10), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2512), UNDEF(0x0), '<C1>.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2512), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>About Arts: <C2>Refreshing Veil<C1>', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>During Command Battles, some enemies can use', UNDEF(0x0), INT(10), UNDEF(0x0), 'bothersome debuffs that interfere with your actions.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Casting the Wind support art Refreshing Veil', UNDEF(0x0), INT(10), UNDEF(0x0), '<C2>removes debuffs<C1> from allies within range.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Furthermore, it applies the <C0><I330><C2>Debuff Immune<C1> state', UNDEF(0x0), INT(10), UNDEF(0x0), 'for 4 turns, so be sure to make use of it.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Purchase an <C2>Arts Plugin<C1> at a workshop or factory,', UNDEF(0x0), INT(10), UNDEF(0x0), 'after which you can set it to the ally of your choice via', UNDEF(0x0), INT(10), UNDEF(0x0), 'the Orbments Menu.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-12.880996704101562), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-16.862998962402344), UNDEF(0x0), FLOAT(205.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.59999942779541), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_23_00_END

    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    Command("Cmd_text_06", [INT(2), '<#E[3]#M[2]#B_0><K>', '(Um canal subterrâneo... Com certeza haverá', INT(10), 'perigo nos esperando aqui embaixo.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_2#M[2]#B_0><K>', '(Agora é a hora de mostrar o quanto eu aprendi!)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Feri agora pode usar o S-Craft', INT(10), INT(21), INT(2512), '<C1>.', INT(16)])
    CallFunction("chr_status_add_craft", [INT(2), INT(2512)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Sobre Artes: <C2>Refreshing Veil<C1>', INT(16)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Durante Batalhas de Comando, alguns inimigos podem usar', INT(10), 'debuffs incômodos que interferem em suas ações.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Conjurar a arte de suporte de Vento Refreshing Veil', INT(10), '<C2>remove debuffs<C1> de aliados dentro do alcance.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Além disso, aplica o estado <C0><I330><C2>Imune a Debuff<C1>', INT(10), 'por 4 turnos, então certifique-se de usá-lo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Compre um <C2>Plugin de Artes<C1> em uma oficina ou fábrica,', INT(10), 'depois você pode defini-lo para o aliado de sua escolha via', INT(10), 'Menu de Orbments.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-12.880996704101562), FLOAT(52.0), FLOAT(-16.862998962402344), FLOAT(205.0)])
    CallFunction("camera_rotate", [FLOAT(3.59999942779541), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2d93f
    set_current_function("EV_01_24_00_MONS_ATK")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.799999237060547), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

#Instructions EV_01_24_00_MONS_ATK

    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(28), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), FLOAT(0.0), FLOAT(2.799999237060547), FLOAT(2.0), FLOAT(20.0), FLOAT(0.0), FLOAT(-20.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), '', INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2d9ff
    set_current_function("EV_01_24_00_JUMP")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJump', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvLand', UNDEF(0x0)],
    )

#Instructions EV_01_24_00_JUMP

    Command("SetAnimation", [INT(65534), INT(2), 'AniEvJump', FLOAT(0.04999999701976776), FLOAT(1.1999998092651367)])
    CallFunction("chr_set_animeclip_frame", [INT(65534), LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(11), INT(0)])
    CallFunction("chr_jump_to", [INT(65534), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(0.1499999761581421), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvLand'])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2daf9
    set_current_function("EV_01_24_00_BACKSTEP")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvLand', UNDEF(0x0)],
    )

#Instructions EV_01_24_00_BACKSTEP

    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlBackStep', FLOAT(0.04999999701976776), FLOAT(1.1999998092651367)])
    CallFunction("chr_set_animeclip_frame", [INT(65534), LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(10), INT(0)])
    CallFunction("chr_jump_to", [INT(65534), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvLand'])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2dbf3
    set_current_function("EV_01_24_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(250), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.92298889160156), UNDEF(0x0), FLOAT(52.48500061035156), UNDEF(0x0), FLOAT(-321.6629638671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.719999313354492), UNDEF(0x0), FLOAT(12.879997253417969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9229998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'battle/atk_mon3013_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(61026), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(61027), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61025), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniStealthMode', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(61026), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(61027), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_0#G[5]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61027), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.88499450683594), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-320.1400146484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(64.7559814453125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-319.0059814453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(62.80799865722656), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-319.39990234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(62.47099304199219), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-317.2249755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(64.58200073242188), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-316.6949462890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(63.498992919921875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-315.659912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(63.43598937988281), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-318.0928955078125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(65.50198364257812), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-317.7669677734375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0), FLOAT(64.16897583007812), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-329.4559326171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(61026), UNDEF(0x0), FLOAT(68.2249755859375), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-334.0469970703125), UNDEF(0x0), FLOAT(161.7469482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(61027), UNDEF(0x0), FLOAT(59.858001708984375), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-334.0439453125), UNDEF(0x0), FLOAT(184.2449951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.88499450683594), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-321.6949462890625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(64.7559814453125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-321.0989990234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(62.80799865722656), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-321.3629150390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(62.47099304199219), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-319.9119873046875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(64.58200073242188), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-319.492919921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(63.498992919921875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-318.85693359375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(63.43598937988281), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-320.39697265625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(65.50198364257812), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-320.3909912109375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6329998970031738), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36600), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'What the...?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(73.95999145507812), UNDEF(0x0), FLOAT(51.53399658203125), UNDEF(0x0), FLOAT(-334.4019775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.25997924804688), UNDEF(0x0), FLOAT(51.51399230957031), UNDEF(0x0), FLOAT(-329.9580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(73.60198974609375), UNDEF(0x0), FLOAT(51.95399475097656), UNDEF(0x0), FLOAT(-335.054931640625), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.14398193359375), UNDEF(0x0), FLOAT(51.17399597167969), UNDEF(0x0), FLOAT(-347.10595703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.09098815917969), UNDEF(0x0), FLOAT(51.43598937988281), UNDEF(0x0), FLOAT(-348.5718994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.18499755859375), UNDEF(0x0), FLOAT(51.08399963378906), UNDEF(0x0), FLOAT(-347.1959228515625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.8389892578125), UNDEF(0x0), FLOAT(51.33299255371094), UNDEF(0x0), FLOAT(-347.39990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.226997375488281), UNDEF(0x0), FLOAT(-95.322998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4369993209838867), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(65.2760009765625), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-344.9459228515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(67.03799438476562), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.0919189453125), UNDEF(0x0), FLOAT(230.7779541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(64.07699584960938), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-345.364013671875), UNDEF(0x0), FLOAT(185.07098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(62.0989990234375), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-347.23291015625), UNDEF(0x0), FLOAT(103.00198364257812), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(66.46600341796875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-344.948974609375), UNDEF(0x0), FLOAT(203.59197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(62.675994873046875), UNDEF(0x0), FLOAT(51.07899475097656), UNDEF(0x0), FLOAT(-344.345947265625), UNDEF(0x0), FLOAT(157.64300537109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(62.30499267578125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.117919921875), UNDEF(0x0), FLOAT(129.751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(67.33297729492188), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-347.386962890625), UNDEF(0x0), FLOAT(266.1639404296875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M[2]#B_0><KR>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), "There's no one here, but...what the heck's with this", UNDEF(0x0), INT(10), UNDEF(0x0), 'pile of clothes?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.11297607421875), UNDEF(0x0), FLOAT(51.10499572753906), UNDEF(0x0), FLOAT(-347.18896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.394989013671875), UNDEF(0x0), FLOAT(51.667999267578125), UNDEF(0x0), FLOAT(-346.23291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.21697998046875), UNDEF(0x0), FLOAT(51.05799865722656), UNDEF(0x0), FLOAT(-346.9739990234375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), "There's also some protective gear mixed in with", UNDEF(0x0), INT(10), UNDEF(0x0), 'the rest.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_2#B_0><K>', UNDEF(0x0), "Look, this one's leather, like the kind dumbasses who", UNDEF(0x0), INT(10), UNDEF(0x0), "think they're hot shit like to wear.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_A#M_2#B_0><KR>', UNDEF(0x0), "You looked in the mirror lately? Just askin'.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.01699829101562), UNDEF(0x0), FLOAT(51.701995849609375), UNDEF(0x0), FLOAT(-345.52197265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.946998596191406), UNDEF(0x0), FLOAT(-36.80299377441406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7189998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(65.03598022460938), UNDEF(0x0), FLOAT(51.11199951171875), UNDEF(0x0), FLOAT(-347.0050048828125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41040), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "This suit here's a brand that Calvard mafiosos", UNDEF(0x0), INT(10), UNDEF(0x0), 'typically wear.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(66.63998413085938), UNDEF(0x0), FLOAT(51.108001708984375), UNDEF(0x0), FLOAT(-346.7559814453125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'And this protective gear is a jaeg—wait, no, the', UNDEF(0x0), INT(10), UNDEF(0x0), "material quality isn't good enough to be that.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.38299560546875), UNDEF(0x0), FLOAT(52.37599182128906), UNDEF(0x0), FLOAT(-344.7689208984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8269996643066406), UNDEF(0x0), FLOAT(96.39700317382812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8409996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_0#G[5]#M_2#B_0><KR>', UNDEF(0x0), 'It appears to be low-grade apparel from a major', UNDEF(0x0), INT(10), UNDEF(0x0), 'weapons manufacturer.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L[1]#G[5]#M_2#B_0><KR>', UNDEF(0x0), 'It likely belongs to a small-scale armed force of some', UNDEF(0x0), INT(10), UNDEF(0x0), 'kind—jaeger dropouts, perhaps.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Got'cha. Good to...<w1000>know.", UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.608001708984375), UNDEF(0x0), FLOAT(52.31498718261719), UNDEF(0x0), FLOAT(-344.4580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.58799743652344), UNDEF(0x0), FLOAT(52.1719970703125), UNDEF(0x0), FLOAT(-345.001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.649993896484375), UNDEF(0x0), FLOAT(52.50498962402344), UNDEF(0x0), FLOAT(-344.387939453125), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(64.89199829101562), UNDEF(0x0), FLOAT(51.07598876953125), UNDEF(0x0), FLOAT(-344.2579345703125), UNDEF(0x0), FLOAT(276.3800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(65.24398803710938), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-344.9549560546875), UNDEF(0x0), FLOAT(285.201904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(61.41899108886719), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.3399658203125), UNDEF(0x0), FLOAT(33.201995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(65.64297485351562), UNDEF(0x0), FLOAT(51.0679931640625), UNDEF(0x0), FLOAT(-343.56396484375), UNDEF(0x0), FLOAT(258.29296875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(65.927001953125), UNDEF(0x0), FLOAT(51.084991455078125), UNDEF(0x0), FLOAT(-344.699951171875), UNDEF(0x0), FLOAT(279.06494140625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(302.1859130859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(14.751998901367188), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31338), UNDEF(0x0), 'A-Are you all right, Risette?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31339), UNDEF(0x0), "You're lookin' a little pale there.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.45899963378906), UNDEF(0x0), FLOAT(52.4119873046875), UNDEF(0x0), FLOAT(-344.927978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.236000061035156), UNDEF(0x0), FLOAT(-146.3609619140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7619996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_0#G[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31340), UNDEF(0x0), "There's no need to worry. My vitals are within normal", UNDEF(0x0), INT(10), UNDEF(0x0), 'limits.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31341), UNDEF(0x0), "Yeah, I don't buy that for a second.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.29098510742188), UNDEF(0x0), FLOAT(52.334991455078125), UNDEF(0x0), FLOAT(-344.8529052734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.56399917602539), UNDEF(0x0), FLOAT(88.35897827148438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6409997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31342), UNDEF(0x0), 'Along the way, I noticed your speed in deploying', UNDEF(0x0), INT(10), UNDEF(0x0), 'shards has dropped considerably.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31343), UNDEF(0x0), "Now that you mention it, you're right!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.4119873046875), UNDEF(0x0), FLOAT(52.49598693847656), UNDEF(0x0), FLOAT(-343.9669189453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.75600004196167), UNDEF(0x0), FLOAT(84.718994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7100000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.41998291015625), UNDEF(0x0), FLOAT(52.49299621582031), UNDEF(0x0), FLOAT(-344.055908203125), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31344), UNDEF(0x0), "Though it's less apparent on account of your artificial", UNDEF(0x0), INT(10), UNDEF(0x0), 'body, your breathing is irregular.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31345), UNDEF(0x0), 'Take a moment to rest your eyes and recollect', UNDEF(0x0), INT(10), UNDEF(0x0), 'yourself. That should help put you at ease.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31346), UNDEF(0x0), 'I understand...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.76499938964844), UNDEF(0x0), FLOAT(51.865997314453125), UNDEF(0x0), FLOAT(-344.490966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.323997497558594), UNDEF(0x0), FLOAT(-59.84098815917969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8639998435974121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0079998970031738), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(63.70500183105469), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-345.282958984375), UNDEF(0x0), FLOAT(316.5159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[9]#M[#50sH#60w2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[#50s3]#M[#50s8+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[#70s1]#M[#70s2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.69099426269531), UNDEF(0x0), FLOAT(52.41600036621094), UNDEF(0x0), FLOAT(-345.2529296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.275997161865234), UNDEF(0x0), FLOAT(-138.32098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[9]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[110[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(25.888999938964844), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.69099426269531), UNDEF(0x0), FLOAT(52.53399658203125), UNDEF(0x0), FLOAT(-345.2550048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.515998840332031), UNDEF(0x0), FLOAT(177.47900390625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.25600004196167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9819998741149902), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(65.17999267578125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-345.19091796875), UNDEF(0x0), FLOAT(285.201904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31347), UNDEF(0x0), '<S5>Hey!', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.92498779296875), UNDEF(0x0), FLOAT(52.576995849609375), UNDEF(0x0), FLOAT(-344.429931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.795997619628906), UNDEF(0x0), FLOAT(135.39898681640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2649998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.98898315429688), UNDEF(0x0), FLOAT(52.576995849609375), UNDEF(0x0), FLOAT(-344.365966796875), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(61.20298767089844), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.197998046875), UNDEF(0x0), FLOAT(33.201995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31348), UNDEF(0x0), '<S5>Get back!', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_JUMP', UNDEF(0x0), FLOAT(71.6829833984375), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-344.242919921875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_JUMP', UNDEF(0x0), FLOAT(72.56500244140625), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-345.7589111328125), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_JUMP', UNDEF(0x0), FLOAT(71.30999755859375), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.6029052734375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_JUMP', UNDEF(0x0), FLOAT(59.88299560546875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-350.2589111328125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_JUMP', UNDEF(0x0), FLOAT(57.998992919921875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.719970703125), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(61025), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_BACKSTEP', UNDEF(0x0), FLOAT(72.343994140625), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-342.1749267578125), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41112), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_BACKSTEP', UNDEF(0x0), FLOAT(60.761993408203125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-351.346923828125), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.4219970703125), UNDEF(0x0), FLOAT(51.873992919921875), UNDEF(0x0), FLOAT(-345.4439697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8759994506835938), UNDEF(0x0), FLOAT(162.7989501953125), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.677000045776367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.32498168945312), UNDEF(0x0), FLOAT(51.45899963378906), UNDEF(0x0), FLOAT(-345.094970703125), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8759994506835938), UNDEF(0x0), FLOAT(162.7989501953125), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.466999053955078), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_JUMP', UNDEF(0x0), FLOAT(59.196990966796875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-347.8759765625), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41083), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(75.89999389648438), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61025), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0), FLOAT(64.16897583007812), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-338.118896484375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(61025), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_24_00_MONS_ATK', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.93499755859375), UNDEF(0x0), FLOAT(52.15699768066406), UNDEF(0x0), FLOAT(-339.10400390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.27400016784668), UNDEF(0x0), FLOAT(35.07598876953125), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.857999801635742), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.3179931640625), UNDEF(0x0), FLOAT(53.498992919921875), UNDEF(0x0), FLOAT(-339.0050048828125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.677997589111328), UNDEF(0x0), FLOAT(-10.083999633789062), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.670999526977539), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(61025), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41565), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.082000732421875), UNDEF(0x0), FLOAT(52.373992919921875), UNDEF(0x0), FLOAT(-350.4659423828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.717998504638672), UNDEF(0x0), FLOAT(158.71600341796875), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3829998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.717998504638672), UNDEF(0x0), FLOAT(158.71600341796875), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.561999797821045), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[3]#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31349), UNDEF(0x0), 'Wh-Wh-Wha...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(71.4219970703125), UNDEF(0x0), FLOAT(52.33099365234375), UNDEF(0x0), FLOAT(-345.2459716796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.481998443603516), UNDEF(0x0), FLOAT(173.4759521484375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.160999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(71.5059814453125), UNDEF(0x0), FLOAT(52.33299255371094), UNDEF(0x0), FLOAT(-345.2369384765625), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31350), UNDEF(0x0), 'A-An evil shaitan...!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(61026), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(61027), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(61026), UNDEF(0x0), FLOAT(68.97000122070312), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-336.304931640625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(61027), UNDEF(0x0), FLOAT(59.66499328613281), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-336.64794921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(61027), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.88099670410156), UNDEF(0x0), FLOAT(53.511993408203125), UNDEF(0x0), FLOAT(-336.9649658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.241999626159668), UNDEF(0x0), FLOAT(68.67599487304688), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.48499870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.18798828125), UNDEF(0x0), FLOAT(53.055999755859375), UNDEF(0x0), FLOAT(-336.909912109375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.917999267578125), UNDEF(0x0), FLOAT(64.43597412109375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.458000183105469), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(71.5889892578125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-344.2080078125), UNDEF(0x0), FLOAT(308.3800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(71.40298461914062), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.5439453125), UNDEF(0x0), FLOAT(320.8509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(60.8699951171875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-351.243896484375), UNDEF(0x0), FLOAT(11.491996765136719), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(59.22898864746094), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-347.8509521484375), UNDEF(0x0), FLOAT(20.541000366210938), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(72.37997436523438), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-342.0869140625), UNDEF(0x0), FLOAT(298.9459228515625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(59.88299560546875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-350.2589111328125), UNDEF(0x0), FLOAT(14.751998901367188), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(72.61898803710938), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-345.805908203125), UNDEF(0x0), FLOAT(307.583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(57.998992919921875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-346.719970703125), UNDEF(0x0), FLOAT(31.638999938964844), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(61027), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(61027), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(61027), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(61027), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(61026), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(61026), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(61026), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(61026), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.92498779296875), UNDEF(0x0), FLOAT(52.27299499511719), UNDEF(0x0), FLOAT(-349.751953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4019994735717773), UNDEF(0x0), FLOAT(164.83599853515625), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.328000068664551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31351), UNDEF(0x0), 'Just like before!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31352), UNDEF(0x0), 'Bastard!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.78599548339844), UNDEF(0x0), FLOAT(52.27099609375), UNDEF(0x0), FLOAT(-346.22900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5219993591308594), UNDEF(0x0), FLOAT(83.635986328125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.120999336242676), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.79399108886719), UNDEF(0x0), FLOAT(52.27398681640625), UNDEF(0x0), FLOAT(-346.3009033203125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31353), UNDEF(0x0), "Risette, don't!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.98500061035156), UNDEF(0x0), FLOAT(52.4119873046875), UNDEF(0x0), FLOAT(-346.5899658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.681999206542969), UNDEF(0x0), FLOAT(-106.323974609375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9789998531341553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.99299621582031), UNDEF(0x0), FLOAT(52.41400146484375), UNDEF(0x0), FLOAT(-346.618896484375), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E[#60sDDC]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31354), UNDEF(0x0), "I'm fine, really...! If we split up, we can—!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.375), UNDEF(0x0), FLOAT(51.65599060058594), UNDEF(0x0), FLOAT(-340.055908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7579998970031738), UNDEF(0x0), FLOAT(-23.52399444580078), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.241996765136719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.06298828125), UNDEF(0x0), FLOAT(52.50498962402344), UNDEF(0x0), FLOAT(-338.8519287109375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6379995346069336), UNDEF(0x0), FLOAT(-16.083999633789062), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.892999649047852), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.699996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41566), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61025), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL00', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31355), UNDEF(0x0), "There's no time to argue! Look alive!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31356), UNDEF(0x0), 'Here it comes!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_24_00

    CallFunction("EVENT_BEGIN", [INT(250)])
    CallFunction("camera_lookat", [FLOAT(63.92298889160156), FLOAT(52.48500061035156), FLOAT(-321.6629638671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.719999313354492), FLOAT(12.879997253417969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9229998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'battle/atk_mon3013_00', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61025), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61026), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61027), INT(0), INT(0)])
    Command("SetAnimation", [INT(61025), INT(2), 'AniStealthMode', INT(0)])
    CallFunction("CHR_ERASE", [INT(61025)])
    CallFunction("CHR_ERASE", [INT(61026)])
    CallFunction("CHR_ERASE", [INT(61027)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_0#G[5]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(61027), INT(3), 'AniEFactor'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.88499450683594), FLOAT(51.0), FLOAT(-320.1400146484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(64.7559814453125), FLOAT(51.0), FLOAT(-319.0059814453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(62.80799865722656), FLOAT(51.0), FLOAT(-319.39990234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(62.47099304199219), FLOAT(51.0), FLOAT(-317.2249755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(64.58200073242188), FLOAT(51.0), FLOAT(-316.6949462890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(63.498992919921875), FLOAT(51.0), FLOAT(-315.659912109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(63.43598937988281), FLOAT(51.0), FLOAT(-318.0928955078125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(65.50198364257812), FLOAT(51.0), FLOAT(-317.7669677734375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(61025), FLOAT(64.16897583007812), FLOAT(51.0), FLOAT(-329.4559326171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(61026), FLOAT(68.2249755859375), FLOAT(51.0260009765625), FLOAT(-334.0469970703125), FLOAT(161.7469482421875)])
    CallFunction("chr_set_pos", [INT(61027), FLOAT(59.858001708984375), FLOAT(51.0260009765625), FLOAT(-334.0439453125), FLOAT(184.2449951171875)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(63.88499450683594), FLOAT(51.0), FLOAT(-321.6949462890625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(2), FLOAT(64.7559814453125), FLOAT(51.0), FLOAT(-321.0989990234375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(3), FLOAT(62.80799865722656), FLOAT(51.0), FLOAT(-321.3629150390625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(4), FLOAT(62.47099304199219), FLOAT(51.0), FLOAT(-319.9119873046875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(5), FLOAT(64.58200073242188), FLOAT(51.0), FLOAT(-319.492919921875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(6), FLOAT(63.498992919921875), FLOAT(51.0), FLOAT(-318.85693359375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(10), FLOAT(63.43598937988281), FLOAT(51.0), FLOAT(-320.39697265625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(11), FLOAT(65.50198364257812), FLOAT(51.0), FLOAT(-320.3909912109375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_170"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_170")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_171"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_171")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_172"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_172")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_173"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_173")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_174"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_174")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_175"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_175")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_176"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_176")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_177"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_177")

    CallFunction("camera_distance", [FLOAT(1.6329998970031738), INT(10), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36600)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-4.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Mas o que...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(73.95999145507812), FLOAT(51.53399658203125), FLOAT(-334.4019775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(66.25997924804688), FLOAT(51.51399230957031), FLOAT(-329.9580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(73.60198974609375), FLOAT(51.95399475097656), FLOAT(-335.054931640625), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.14398193359375), FLOAT(51.17399597167969), FLOAT(-347.10595703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(62.09098815917969), FLOAT(51.43598937988281), FLOAT(-348.5718994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.18499755859375), FLOAT(51.08399963378906), FLOAT(-347.1959228515625), FLOAT(3.0), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.8389892578125), FLOAT(51.33299255371094), FLOAT(-347.39990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.226997375488281), FLOAT(-95.322998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4369993209838867), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(65.2760009765625), FLOAT(51.0), FLOAT(-344.9459228515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(67.03799438476562), FLOAT(51.0), FLOAT(-346.0919189453125), FLOAT(230.7779541015625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(64.07699584960938), FLOAT(51.0), FLOAT(-345.364013671875), FLOAT(185.07098388671875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(62.0989990234375), FLOAT(51.0), FLOAT(-347.23291015625), FLOAT(103.00198364257812)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(66.46600341796875), FLOAT(51.0), FLOAT(-344.948974609375), FLOAT(203.59197998046875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(62.675994873046875), FLOAT(51.07899475097656), FLOAT(-344.345947265625), FLOAT(157.64300537109375)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(62.30499267578125), FLOAT(51.0), FLOAT(-346.117919921875), FLOAT(129.751953125)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(67.33297729492188), FLOAT(51.0), FLOAT(-347.386962890625), FLOAT(266.1639404296875)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSquat'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvMaekagamiLoop', INT(0)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvKatatedakiLoop', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(4), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(11), INT(10), INT(1)])
    CallFunction("chr_look_dir", [INT(0), INT(-30), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(2), INT(-30), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(3), INT(-30), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(4), INT(-30), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(10), INT(-30), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(5), INT(-30), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(6), INT(-20), INT(0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M[2]#B_0><KR>', '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0><K>', 'Não tem ninguém aqui, mas... que diabo é essa', INT(10), 'pilha de roupas?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.11297607421875), FLOAT(51.10499572753906), FLOAT(-347.18896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(63.394989013671875), FLOAT(51.667999267578125), FLOAT(-346.23291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.21697998046875), FLOAT(51.05799865722656), FLOAT(-346.9739990234375), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0><K>', 'Também tem alguns equipamentos de proteção misturados com', INT(10), 'o resto.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_2#B_0><K>', 'Olha, essa aqui é de couro, do tipo que os idiotas que', INT(10), 'se acham os tais gostam de usar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(3), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_A#M_2#B_0><KR>', 'Você se olhou no espelho ultimamente? Só perguntando.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(66.01699829101562), FLOAT(51.701995849609375), FLOAT(-345.52197265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.946998596191406), FLOAT(-36.80299377441406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7189998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(65.03598022460938), FLOAT(51.11199951171875), FLOAT(-347.0050048828125), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(0), INT(-30), INT(0), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvSquat'])
    CallFunction("sound_play_se", [INT(41040), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Esse terno aqui é de uma marca que os mafiosos de Calvard', INT(10), 'costumam usar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(2), FLOAT(66.63998413085938), FLOAT(51.108001708984375), FLOAT(-346.7559814453125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0><K>', 'E esse equipamento de proteção é de um jaeg—espera, não, a', INT(10), 'qualidade do material não é boa o suficiente pra isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.38299560546875), FLOAT(52.37599182128906), FLOAT(-344.7689208984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8269996643066406), FLOAT(96.39700317382812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8409996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(6), '<#L_0#G[5]#M_2#B_0><KR>', 'Parece ser vestuário de baixa qualidade de um grande', INT(10), 'fabricante de armas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#L[1]#G[5]#M_2#B_0><KR>', 'Provavelmente pertence a algum tipo de força armada ', INT(10), 'de pequena escala... desistentes de jaeger, talvez.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(6), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvSquatEnd'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Entendi. Bom...<w1000>saber.'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(0), '#L_7#G[2]#M_2#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.608001708984375), FLOAT(52.31498718261719), FLOAT(-344.4580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(63.58799743652344), FLOAT(52.1719970703125), FLOAT(-345.001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.649993896484375), FLOAT(52.50498962402344), FLOAT(-344.387939453125), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(2), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(64.89199829101562), FLOAT(51.07598876953125), FLOAT(-344.2579345703125), FLOAT(276.3800048828125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(65.24398803710938), FLOAT(51.0), FLOAT(-344.9549560546875), FLOAT(285.201904296875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(61.41899108886719), FLOAT(51.0), FLOAT(-346.3399658203125), FLOAT(33.201995849609375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(65.64297485351562), FLOAT(51.0679931640625), FLOAT(-343.56396484375), FLOAT(258.29296875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(65.927001953125), FLOAT(51.084991455078125), FLOAT(-344.699951171875), FLOAT(279.06494140625)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(6), FLOAT(0.5)])
    CallFunction("chr_face", [INT(2), '#L_7#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#L_7#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[2]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(3), FLOAT(302.1859130859375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(14.751998901367188), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', INT(11), INT(31338), 'V-Você está bem, Risette?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(31339), 'Você tá parecendo meio pálida.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.45899963378906), FLOAT(52.4119873046875), FLOAT(-344.927978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.236000061035156), FLOAT(-146.3609619140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7619996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(7.0), FLOAT(2.0)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(6), '<#L_0#G[5]#M_0#B_0>', INT(11), INT(31340), 'Não há necessidade de se preocupar. Meus sinais vitais estão dentro dos limites', INT(10), 'normais.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTeburiRyote'])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', INT(11), INT(31341), 'É, eu não engulo essa nem por um segundo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(65.29098510742188), FLOAT(52.334991455078125), FLOAT(-344.8529052734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.56399917602539), FLOAT(88.35897827148438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6409997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B_0>', INT(11), INT(31342), 'No caminho, notei que sua velocidade em implantar', INT(10), 'shards caiu consideravelmente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(6), INT(11), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[2]#M_2#B_0>', INT(11), INT(31343), 'Agora que você falou, tem razão!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.4119873046875), FLOAT(52.49598693847656), FLOAT(-343.9669189453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.75600004196167), FLOAT(84.718994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7100000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.41998291015625), FLOAT(52.49299621582031), FLOAT(-344.055908203125), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(7.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', INT(11), INT(31344), 'Embora seja menos aparente por conta do seu corpo', INT(10), 'artificial, sua respiração está irregular.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', INT(11), INT(31345), 'Tire um momento para descansar os olhos e se', INT(10), 'recompor. Isso deve ajudar a te acalmar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6), INT(5), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvKatatedakiEnd'])
    Command("Cmd_text_06", [INT(6), '<#E_8#M_2#B_0>', INT(11), INT(31346), 'Eu entendo...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(6), '#E[9]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(-30), INT(0), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvSquat', INT(-1), FLOAT(0.8999998569488525)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-10.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_lookat", [FLOAT(62.76499938964844), FLOAT(51.865997314453125), FLOAT(-344.490966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.323997497558594), FLOAT(-59.84098815917969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8639998435974121), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0079998970031738), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiLoop', INT(0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(63.70500183105469), FLOAT(51.0), FLOAT(-345.282958984375), FLOAT(316.5159912109375)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_face", [INT(6), '#E[9]#M[#50sH#60w2]#B_0'])
    CallFunction("chr_look_dir", [INT(6), INT(-15), INT(0), FLOAT(1.299999713897705)])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    CallFunction("chr_face", [INT(6), '#E[#50s3]#M[#50s8+5]#B_0'])
    CallFunction("chr_look_dir", [INT(6), INT(-25), INT(0), FLOAT(1.5)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(6), '#E[#70s1]#M[#70s2]#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(63.69099426269531), FLOAT(52.41600036621094), FLOAT(-345.2529296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.275997161865234), FLOAT(-138.32098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(4), '#E[9]#M[H]#B_0'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvHuan'])
    CallFunction("chr_face", [INT(0), '#E[9]#M_0#B_0'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiRyote'])
    CallFunction("chr_face", [INT(3), '#E_8#M_0#B_0'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_face", [INT(10), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSianEnd'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_face", [INT(3), '#E[110[autoE0]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(25.888999938964844), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(63.69099426269531), FLOAT(52.53399658203125), FLOAT(-345.2550048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.515998840332031), FLOAT(177.47900390625), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.25600004196167), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9819998741149902), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(6), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(65.17999267578125), FLOAT(51.0), FLOAT(-345.19091796875), FLOAT(285.201904296875)])
    CallFunction("CHR_SHOW", [INT(61025)])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(3), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("EMO_BIKHATE", [INT(3), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_2#B_0#S_1>', INT(11), INT(31347), '<S5>Ei!'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("camera_lookat", [FLOAT(64.92498779296875), FLOAT(52.576995849609375), FLOAT(-344.429931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.795997619628906), FLOAT(135.39898681640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2649998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.98898315429688), FLOAT(52.576995849609375), FLOAT(-344.365966796875), FLOAT(0.3999999761581421), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(4.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(61.20298767089844), FLOAT(51.0), FLOAT(-346.197998046875), FLOAT(33.201995849609375)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiRyoteEnd', INT(-1), FLOAT(1.5)])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(2), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(0), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(2), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(5), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(11), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(10), INT(3), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(3), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(3), FLOAT(0.3999999761581421)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[3]#M_6#B_0#S_1>', INT(11), INT(31348), '<S5>Para trás!'])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    Command("Cmd_system_03", [INT(0), INT(0), 'EV_01_24_00_JUMP', FLOAT(71.6829833984375), FLOAT(51.0), FLOAT(-344.242919921875), INT(0)])
    Command("Cmd_system_03", [INT(11), INT(0), 'EV_01_24_00_JUMP', FLOAT(72.56500244140625), FLOAT(51.0), FLOAT(-345.7589111328125), INT(3)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(-2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_f", [INT(5)])
    Command("Cmd_system_03", [INT(2), INT(0), 'EV_01_24_00_JUMP', FLOAT(71.30999755859375), FLOAT(51.0), FLOAT(-346.6029052734375), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    CallFunction("chr_face", [INT(10), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(4), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0#S_1'])
    Command("Cmd_system_03", [INT(10), INT(0), 'EV_01_24_00_JUMP', FLOAT(59.88299560546875), FLOAT(51.0), FLOAT(-350.2589111328125), INT(0)])
    Command("Cmd_system_03", [INT(6), INT(0), 'EV_01_24_00_JUMP', FLOAT(57.998992919921875), FLOAT(51.0), FLOAT(-346.719970703125), INT(5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(10), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(4), INT(61025), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(6), INT(61025), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(5), INT(0), 'EV_01_24_00_BACKSTEP', FLOAT(72.343994140625), FLOAT(51.0), FLOAT(-342.1749267578125), INT(10)])
    CallFunction("sound_play_se", [INT(41112), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("Cmd_system_03", [INT(3), INT(0), 'EV_01_24_00_BACKSTEP', FLOAT(60.761993408203125), FLOAT(51.0), FLOAT(-351.346923828125), INT(10)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    CallFunction("camera_lookat", [FLOAT(64.4219970703125), FLOAT(51.873992919921875), FLOAT(-345.4439697265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.8759994506835938), FLOAT(162.7989501953125), FLOAT(7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.677000045776367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.32498168945312), FLOAT(51.45899963378906), FLOAT(-345.094970703125), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.8759994506835938), FLOAT(162.7989501953125), FLOAT(7.0), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.466999053955078), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(4), INT(0), 'EV_01_24_00_JUMP', FLOAT(59.196990966796875), FLOAT(51.0), FLOAT(-347.8759765625), INT(0)])
    CallFunction("sound_play_se", [INT(41083), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(75.89999389648438), FLOAT(230.0), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(61025), INT(2), 'AniEvBtlAttack1', INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(61025), INT(17), INT(0)])
    CallFunction("chr_move_to", [INT(61025), FLOAT(64.16897583007812), FLOAT(51.0), FLOAT(-338.118896484375), FLOAT(40.0), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(61025), INT(0), 'EV_01_24_00_MONS_ATK'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("set_game_speed", [FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), INT(1), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_play_battle_bgmset", [INT(30), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(63.93499755859375), FLOAT(52.15699768066406), FLOAT(-339.10400390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.27400016784668), FLOAT(35.07598876953125), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.857999801635742), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.3179931640625), FLOAT(53.498992919921875), FLOAT(-339.0050048828125), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.677997589111328), FLOAT(-10.083999633789062), FLOAT(7.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.670999526977539), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(61025), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("sound_play_se", [INT(41565), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(60.082000732421875), FLOAT(52.373992919921875), FLOAT(-350.4659423828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.717998504638672), FLOAT(158.71600341796875), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3829998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.717998504638672), FLOAT(158.71600341796875), FLOAT(8.0), INT(7), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.561999797821045), INT(7), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(6.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#L_7#G[3]#M[F]#B_0'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvSquatLoop', INT(0)])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(31349), 'O-O-Que...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(71.4219970703125), FLOAT(52.33099365234375), FLOAT(-345.2459716796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.481998443603516), FLOAT(173.4759521484375), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.160999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(71.5059814453125), FLOAT(52.33299255371094), FLOAT(-345.2369384765625), INT(8), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(31350), 'U-Um shaitan maligno...!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_SHOW", [INT(61026)])
    CallFunction("CHR_SHOW", [INT(61027)])
    CallFunction("chr_move_to", [INT(61026), FLOAT(68.97000122070312), FLOAT(51.0260009765625), FLOAT(-336.304931640625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(61027), FLOAT(59.66499328613281), FLOAT(51.0260009765625), FLOAT(-336.64794921875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_178"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(61027), LoadResult(0)])

    Label("Loc_178")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(63.88099670410156), FLOAT(53.511993408203125), FLOAT(-336.9649658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.241999626159668), FLOAT(68.67599487304688), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.48499870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(60.18798828125), FLOAT(53.055999755859375), FLOAT(-336.909912109375), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.917999267578125), FLOAT(64.43597412109375), FLOAT(-3.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.458000183105469), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-12.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(71.5889892578125), FLOAT(51.0), FLOAT(-344.2080078125), FLOAT(308.3800048828125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(71.40298461914062), FLOAT(51.0), FLOAT(-346.5439453125), FLOAT(320.8509521484375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(60.8699951171875), FLOAT(51.0), FLOAT(-351.243896484375), FLOAT(11.491996765136719)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(59.22898864746094), FLOAT(51.0), FLOAT(-347.8509521484375), FLOAT(20.541000366210938)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(72.37997436523438), FLOAT(51.0), FLOAT(-342.0869140625), FLOAT(298.9459228515625)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(59.88299560546875), FLOAT(51.0), FLOAT(-350.2589111328125), FLOAT(14.751998901367188)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(72.61898803710938), FLOAT(51.0), FLOAT(-345.805908203125), FLOAT(307.583984375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(57.998992919921875), FLOAT(51.0), FLOAT(-346.719970703125), FLOAT(31.638999938964844)])
    CallFunction("chr_look_chr", [INT(3), INT(61027), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(61027), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(61027), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(61027), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(61026), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(61026), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(61026), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(61026), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(59.92498779296875), FLOAT(52.27299499511719), FLOAT(-349.751953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.4019994735717773), FLOAT(164.83599853515625), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.328000068664551), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(31351), 'Igualzinho a antes!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(31352), 'Desgraçado!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvSquatEnd', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(6), FLOAT(0.7999999523162842), INT(0)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(59.78599548339844), FLOAT(52.27099609375), FLOAT(-346.22900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.5219993591308594), FLOAT(83.635986328125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.120999336242676), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(59.79399108886719), FLOAT(52.27398681640625), FLOAT(-346.3009033203125), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(13.0)])
    CallFunction("chr_face", [INT(6), '#E_6#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed', INT(-1), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(0), INT(6), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(31353), 'Risette, não!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(57.98500061035156), FLOAT(52.4119873046875), FLOAT(-346.5899658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.681999206542969), FLOAT(-106.323974609375), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9789998531341553), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(57.99299621582031), FLOAT(52.41400146484375), FLOAT(-346.618896484375), INT(8), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(6), FLOAT(0.09999999403953552), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(6), '<#E[#60sDDC]#M_2#B_0>', INT(11), INT(31354), 'Estou bem, sério...! Se nos separarmos, nós podemos...!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.375), FLOAT(51.65599060058594), FLOAT(-340.055908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.7579998970031738), FLOAT(-23.52399444580078), FLOAT(8.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.241996765136719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.06298828125), FLOAT(52.50498962402344), FLOAT(-338.8519287109375), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.6379995346069336), FLOAT(-16.083999633789062), FLOAT(4.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.892999649047852), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.699996948242188), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41566), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(61025), INT(2), 'AniEvAPL00'])
    Command("Cmd_text_06", [INT(5), '<#E_6#M_2#B_0>', INT(11), INT(31355), 'Não temos tempo pra discutir! Fiquem atentos!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', INT(11), INT(31356), 'Lá vem ele!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x32585
    set_current_function("EV_01_24_00_END")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_EV_01_24_00', UNDEF(0x0), 'btl_EV_01_24_00', UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

#Instructions EV_01_24_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_EV_01_24_00', 'btl_EV_01_24_00', INT(128), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x325b5
    set_current_function("EV_01_24_01")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(251), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.81298828125), UNDEF(0x0), FLOAT(51.33099365234375), UNDEF(0x0), FLOAT(-327.9189453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.15299987792969), UNDEF(0x0), FLOAT(51.58399963378906), UNDEF(0x0), FLOAT(-324.8409423828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3chapter01__21', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3chapter01__22', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'battle/cr5113_10_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle/cr5113_10_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'battle/atk_chr5117_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'battle/cr0334_10_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'battle/cr5113_10_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'event/ev3chapter01__23', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon0317', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), '', UNDEF(0x0), 'mon0317', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthMode', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[9]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEQU0329Megane', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'RightArm', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'LeftArm', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(60.70799255371094), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-339.3779296875), UNDEF(0x0), FLOAT(153.947998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(61.48399353027344), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-329.7149658203125), UNDEF(0x0), FLOAT(311.8280029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(67.822998046875), UNDEF(0x0), FLOAT(51.02699279785156), UNDEF(0x0), FLOAT(-329.9549560546875), UNDEF(0x0), FLOAT(39.62699890136719), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(67.28500366210938), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-332.822998046875), UNDEF(0x0), FLOAT(25.828994750976562), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(64.2139892578125), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-339.48291015625), UNDEF(0x0), FLOAT(181.11700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(61.06199645996094), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-331.001953125), UNDEF(0x0), FLOAT(333.947998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(62.37098693847656), UNDEF(0x0), FLOAT(51.04100036621094), UNDEF(0x0), FLOAT(-337.1109619140625), UNDEF(0x0), FLOAT(168.948974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(67.65899658203125), UNDEF(0x0), FLOAT(51.03199768066406), UNDEF(0x0), FLOAT(-339.740966796875), UNDEF(0x0), FLOAT(205.864990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(63.73399353027344), UNDEF(0x0), FLOAT(52.60198974609375), UNDEF(0x0), FLOAT(-333.4339599609375), UNDEF(0x0), FLOAT(180.1099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(52.18798828125), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-324.7169189453125), UNDEF(0x0), FLOAT(142.95697021484375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(55.86799621582031), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-318.68701171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(64.1719970703125), UNDEF(0x0), FLOAT(51.08000183105469), UNDEF(0x0), FLOAT(-344.4630126953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(69.6099853515625), UNDEF(0x0), FLOAT(51.069000244140625), UNDEF(0x0), FLOAT(-327.6439208984375), UNDEF(0x0), FLOAT(222.95599365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(59.3179931640625), UNDEF(0x0), FLOAT(51.06700134277344), UNDEF(0x0), FLOAT(-327.3419189453125), UNDEF(0x0), FLOAT(149.552001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(64.17498779296875), UNDEF(0x0), FLOAT(53.97099304199219), UNDEF(0x0), FLOAT(-343.0889892578125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(64.17498779296875), UNDEF(0x0), FLOAT(53.97099304199219), UNDEF(0x0), FLOAT(-343.0889892578125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(64.17498779296875), UNDEF(0x0), FLOAT(53.97099304199219), UNDEF(0x0), FLOAT(-343.0889892578125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(64.17498779296875), UNDEF(0x0), FLOAT(53.97099304199219), UNDEF(0x0), FLOAT(-343.0889892578125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.756988525390625), UNDEF(0x0), FLOAT(51.9119873046875), UNDEF(0x0), FLOAT(-330.77490234375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36600), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(12), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(12), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.46699523925781), UNDEF(0x0), FLOAT(52.42298889160156), UNDEF(0x0), FLOAT(-337.0718994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.457000732421875), UNDEF(0x0), FLOAT(3.545999526977539), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0479998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(3.3219995498657227), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[8#120w6[autoE6]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31357), UNDEF(0x0), "What is this thing's deal?! Ugh. C'mon, everyone. We", UNDEF(0x0), INT(10), UNDEF(0x0), 'just gotta keep up the pressure!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.47799682617188), UNDEF(0x0), FLOAT(53.65599060058594), UNDEF(0x0), FLOAT(-343.8759765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.66299819946289), UNDEF(0x0), FLOAT(-147.053955078125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.673999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.406999588012695), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31358), UNDEF(0x0), 'Right. If we act in unison, we can—', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41542), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.7239990234375), UNDEF(0x0), FLOAT(52.59098815917969), UNDEF(0x0), FLOAT(-339.5389404296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.097000122070312), UNDEF(0x0), FLOAT(-58.813995361328125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[1]#M[G+8]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31359), UNDEF(0x0), '...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.2559814453125), UNDEF(0x0), FLOAT(52.53399658203125), UNDEF(0x0), FLOAT(-339.4649658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.097000122070312), UNDEF(0x0), FLOAT(16.90599822998047), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2719998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31360), UNDEF(0x0), '<S4>No!', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.01498413085938), UNDEF(0x0), FLOAT(53.25999450683594), UNDEF(0x0), FLOAT(-343.1029052734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.822998046875), UNDEF(0x0), FLOAT(152.94598388671875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.717998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.428997039794922), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(42010), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.87300109863281), UNDEF(0x0), FLOAT(52.584991455078125), UNDEF(0x0), FLOAT(-339.5029296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.496997833251953), UNDEF(0x0), FLOAT(26.26599884033203), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9889998435974121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0269999504089355), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.099998474121094), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L[#70s7]#G[#70s3]#M[#70s8+5]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L[#70s7]#G[#70s7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(58.52398681640625), UNDEF(0x0), FLOAT(51.02799987792969), UNDEF(0x0), FLOAT(-333.6649169921875), UNDEF(0x0), FLOAT(38.342987060546875), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.28599548339844), UNDEF(0x0), FLOAT(52.636993408203125), UNDEF(0x0), FLOAT(-330.491943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.638999938964844), UNDEF(0x0), FLOAT(-134.40899658203125), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5069999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.279998779296875), UNDEF(0x0), FLOAT(52.52899169921875), UNDEF(0x0), FLOAT(-330.3330078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.36199951171875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(400), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.52198791503906), UNDEF(0x0), FLOAT(53.102996826171875), UNDEF(0x0), FLOAT(-332.802001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.196998596191406), UNDEF(0x0), FLOAT(-93.74099731445312), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.3639984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41083), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(269.739013671875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(256.9149169921875), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L[#70s7]#G[#70s4]#M[#70s8+5]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31361), UNDEF(0x0), 'Huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.006988525390625), UNDEF(0x0), FLOAT(52.33599853515625), UNDEF(0x0), FLOAT(-330.7139892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.962997436523438), UNDEF(0x0), FLOAT(38.57899475097656), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1449999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.962997436523438), UNDEF(0x0), FLOAT(38.57899475097656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2869997024536133), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.099998474121094), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(312.5289306640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(306.6329345703125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(296.5289306640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(300.8629150390625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv34505', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(220.95794677734375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(62.48799133300781), UNDEF(0x0), FLOAT(51.02699279785156), UNDEF(0x0), FLOAT(-331.5458984375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L[#70s7]#G[#70s4]#M[#70sH]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31362), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L[#70s7]#G[#70s3]#M[#70sF]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31363), UNDEF(0x0), '...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.20799255371094), UNDEF(0x0), FLOAT(52.62998962402344), UNDEF(0x0), FLOAT(-331.159912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.63699722290039), UNDEF(0x0), FLOAT(-119.18099975585938), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.154998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.699996948242188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L[#70s7]#G[#70s6]#M[#70sF]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31364), UNDEF(0x0), '(Shit, shit, SHIT!)', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.54998779296875), UNDEF(0x0), FLOAT(52.15699768066406), UNDEF(0x0), FLOAT(-330.5489501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.762998580932617), UNDEF(0x0), FLOAT(73.01898193359375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5920000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.399993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.762998580932617), UNDEF(0x0), FLOAT(73.01898193359375), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.25), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.899993896484375), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(42010), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(64.96197509765625), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-330.8070068359375), UNDEF(0x0), FLOAT(265.364990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), "Woman's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31365), UNDEF(0x0), 'I think not!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.266998291015625), UNDEF(0x0), FLOAT(54.14698791503906), UNDEF(0x0), FLOAT(-334.3948974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.156997680664062), UNDEF(0x0), FLOAT(-147.1409912109375), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.631999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.326000213623047), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(42031), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(42031), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41051), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41146), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL02', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41083), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(53.91600036621094), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-339.489990234375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL03', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.542999267578125), UNDEF(0x0), FLOAT(54.016998291015625), UNDEF(0x0), FLOAT(-338.701904296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.196998596191406), UNDEF(0x0), FLOAT(143.77899169921875), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.822999954223633), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41566), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack3', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(351.1129150390625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(549), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'Savage Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31366), UNDEF(0x0), 'Silence, gui.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(54.3389892578125), UNDEF(0x0), FLOAT(52.470001220703125), UNDEF(0x0), FLOAT(-338.072998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.995994567871094), UNDEF(0x0), FLOAT(-150.781005859375), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.883999824523926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.82798767089844), UNDEF(0x0), FLOAT(51.82899475097656), UNDEF(0x0), FLOAT(-337.876953125), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.542999267578125), UNDEF(0x0), FLOAT(-144.843994140625), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4729995727539062), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(60.70799255371094), UNDEF(0x0), FLOAT(51.02799987792969), UNDEF(0x0), FLOAT(-339.3779296875), UNDEF(0x0), FLOAT(275.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(64.2139892578125), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-339.48291015625), UNDEF(0x0), FLOAT(274.3389892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(62.37098693847656), UNDEF(0x0), FLOAT(51.04100036621094), UNDEF(0x0), FLOAT(-337.1109619140625), UNDEF(0x0), FLOAT(262.430908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(67.65899658203125), UNDEF(0x0), FLOAT(51.03399658203125), UNDEF(0x0), FLOAT(-339.740966796875), UNDEF(0x0), FLOAT(279.5928955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(57.03099060058594), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-323.9219970703125), UNDEF(0x0), FLOAT(175.17498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(160), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(53.756988525390625), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-337.220947265625), UNDEF(0x0), FLOAT(60.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.51799011230469), UNDEF(0x0), FLOAT(52.12300109863281), UNDEF(0x0), FLOAT(-337.60791015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.256999969482422), UNDEF(0x0), FLOAT(-8.003997802734375), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8169999122619629), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.80699157714844), UNDEF(0x0), FLOAT(52.326995849609375), UNDEF(0x0), FLOAT(-337.677001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.14299774169922), UNDEF(0x0), FLOAT(174.71600341796875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.109999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.226999282836914), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft01_04', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'RightArm', UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'LeftArm', UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.226999282836914), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(300), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5190000534057617), UNDEF(0x0), FLOAT(0.9700000286102295), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41109), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(54.822998046875), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-345.2939453125), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(9.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.50399780273438), UNDEF(0x0), FLOAT(52.1929931640625), UNDEF(0x0), FLOAT(-346.450927734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.36299991607666), UNDEF(0x0), FLOAT(-51.654998779296875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.781997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(39.233001708984375), UNDEF(0x0), FLOAT(62.94999694824219), UNDEF(0x0), FLOAT(-314.387939453125), UNDEF(0x0), FLOAT(135.23297119140625), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'RightArm', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'LeftArm', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(67.81399536132812), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(-350.43896484375), UNDEF(0x0), FLOAT(312.68896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeakDamage', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(167.0169677734375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(151.11297607421875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(163.20098876953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(185.7259521484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(192.9639892578125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(180.5379638671875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'Tattooed Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31367), UNDEF(0x0), 'Tch.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.29998779296875), UNDEF(0x0), FLOAT(64.11898803710938), UNDEF(0x0), FLOAT(-314.762939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.53199768066406), UNDEF(0x0), FLOAT(63.9639892578125), UNDEF(0x0), FLOAT(-314.47998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.26799011230469), UNDEF(0x0), FLOAT(64.28997802734375), UNDEF(0x0), FLOAT(-314.4189453125), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(131.657958984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(231.0489501953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft01_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(42031), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(42031), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41122), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41330), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41544), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), 'Masked Woman', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31368), UNDEF(0x0), "It's dodging our attacks like before...", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(56.48199462890625), UNDEF(0x0), FLOAT(51.02899169921875), UNDEF(0x0), FLOAT(-335.6708984375), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.688995361328125), UNDEF(0x0), FLOAT(52.04399108886719), UNDEF(0x0), FLOAT(-333.8079833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.602999687194824), UNDEF(0x0), FLOAT(58.194000244140625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.778999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSCraft00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(53.9169921875), UNDEF(0x0), FLOAT(54.44499206542969), UNDEF(0x0), FLOAT(-332.513916015625), UNDEF(0x0), FLOAT(140.906005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(56.38398742675781), UNDEF(0x0), FLOAT(51.02899169921875), UNDEF(0x0), FLOAT(-335.5509033203125), UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41111), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31369), UNDEF(0x0), "It's you...", UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSCraft00_09', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.308990478515625), UNDEF(0x0), FLOAT(52.43699645996094), UNDEF(0x0), FLOAT(-337.218994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.322999954223633), UNDEF(0x0), FLOAT(110.11398315429688), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0379996299743652), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31370), UNDEF(0x0), 'Rix—I mean, Yin?!', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L[17]#G[4]#M_2#B[07]', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[998[autoE8]]#M_2#B[000[autoB0]]', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.572998046875), UNDEF(0x0), FLOAT(52.56098937988281), UNDEF(0x0), FLOAT(-339.4630126953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.92300033569336), UNDEF(0x0), FLOAT(-39.605987548828125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0709996223449707), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.623992919921875), UNDEF(0x0), FLOAT(52.56098937988281), UNDEF(0x0), FLOAT(-339.4208984375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31371), UNDEF(0x0), "The hell're you doin' here?", UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[36[autoE6]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(67.3389892578125), UNDEF(0x0), FLOAT(52.709991455078125), UNDEF(0x0), FLOAT(-349.4769287109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.60800170898438), UNDEF(0x0), FLOAT(51.19099426269531), UNDEF(0x0), FLOAT(-345.407958984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.84298706054688), UNDEF(0x0), FLOAT(53.52398681640625), UNDEF(0x0), FLOAT(-349.656005859375), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41565), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeakEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.9219970703125), UNDEF(0x0), FLOAT(53.98500061035156), UNDEF(0x0), FLOAT(-349.56298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.430000305175781), UNDEF(0x0), FLOAT(143.47296142578125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.72499942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.192999839782715), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41569), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.64898681640625), UNDEF(0x0), FLOAT(52.305999755859375), UNDEF(0x0), FLOAT(-339.2259521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.20999997854232788), UNDEF(0x0), FLOAT(-65.12698364257812), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.256999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(219.583984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(55.58799743652344), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(98.81900024414062), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(346.7999267578125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(16.9219970703125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(96.135986328125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(81.7769775390625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(247.906982421875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-50), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.22698974609375), UNDEF(0x0), FLOAT(51.77299499511719), UNDEF(0x0), FLOAT(-334.0570068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.589996337890625), UNDEF(0x0), FLOAT(-132.0469970703125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.646995544433594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.149993896484375), UNDEF(0x0), FLOAT(-146.08697509765625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.99299621582031), UNDEF(0x0), FLOAT(52.5469970703125), UNDEF(0x0), FLOAT(-339.5830078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.309999465942383), UNDEF(0x0), FLOAT(84.03298950195312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5409998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(64.15597534179688), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-339.2919921875), UNDEF(0x0), FLOAT(163.20098876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31372), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31373), UNDEF(0x0), 'It...seems to have disappeared...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31374), UNDEF(0x0), 'That looks to be the case, but we can ill afford to', UNDEF(0x0), INT(10), UNDEF(0x0), 'drop our guard just yet.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-74.65499877929688), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(62.29798889160156), UNDEF(0x0), FLOAT(51.0260009765625), UNDEF(0x0), FLOAT(-331.48193359375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.12300109863281), UNDEF(0x0), FLOAT(52.417999267578125), UNDEF(0x0), FLOAT(-331.02197265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.261993408203125), UNDEF(0x0), FLOAT(52.631988525390625), UNDEF(0x0), FLOAT(-330.1109619140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.20899963378906), UNDEF(0x0), FLOAT(52.47898864746094), UNDEF(0x0), FLOAT(-330.9329833984375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(311.596923828125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31375), UNDEF(0x0), 'Risette, are you okay?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(195.53399658203125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(325.5069580078125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(341.1689453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(4.246999740600586), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(350.458984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(269.0089111328125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31376), UNDEF(0x0), "Yes, I'm all right. Thank you for earlier, Ms.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Al-Fayed.', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[998[autoE8]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.605987548828125), UNDEF(0x0), FLOAT(52.261993408203125), UNDEF(0x0), FLOAT(-329.7550048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.789999008178711), UNDEF(0x0), FLOAT(31.834999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2699995040893555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31377), UNDEF(0x0), 'Of course! B-But...what was that just now?', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[998[autoE8]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.97097778320312), UNDEF(0x0), FLOAT(52.55198669433594), UNDEF(0x0), FLOAT(-330.8099365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.009998321533203), UNDEF(0x0), FLOAT(48.91499328613281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1039996147155762), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(56.2449951171875), UNDEF(0x0), FLOAT(51.02899169921875), UNDEF(0x0), FLOAT(-335.740966796875), UNDEF(0x0), FLOAT(61.149993896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(56.88999938964844), UNDEF(0x0), FLOAT(51.05299377441406), UNDEF(0x0), FLOAT(-336.803955078125), UNDEF(0x0), FLOAT(56.072998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[3#100w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31378), UNDEF(0x0), 'Damn it. I do NOT like the idea of owing you one.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.57798767089844), UNDEF(0x0), FLOAT(52.11299133300781), UNDEF(0x0), FLOAT(-336.364013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(54.71299743652344), UNDEF(0x0), FLOAT(51.813995361328125), UNDEF(0x0), FLOAT(-339.929931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.2969970703125), UNDEF(0x0), FLOAT(52.352996826171875), UNDEF(0x0), FLOAT(-336.1549072265625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), 'Tattooed Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31379), UNDEF(0x0), "You needn't worry. I acted not out of a desire to", UNDEF(0x0), INT(10), UNDEF(0x0), 'extract you from the jaws of death, but only to drive', UNDEF(0x0), INT(10), UNDEF(0x0), 'my fist into my enemy. That is all.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), 'Masked Woman', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31380), UNDEF(0x0), "Well, I, for one, am relieved you're all safe from", UNDEF(0x0), INT(10), UNDEF(0x0), 'harm.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E[1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(56.243988037109375), UNDEF(0x0), FLOAT(52.425994873046875), UNDEF(0x0), FLOAT(-335.6319580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0839996337890625), UNDEF(0x0), FLOAT(-96.68899536132812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0909996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(56.24699401855469), UNDEF(0x0), FLOAT(52.425994873046875), UNDEF(0x0), FLOAT(-335.658935546875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEQU0329Megane', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41033), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(558), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(576), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(89), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(125), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cvis3_c5113_01', UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(56.977996826171875), UNDEF(0x0), FLOAT(52.623992919921875), UNDEF(0x0), FLOAT(-336.7908935546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.39599609375), UNDEF(0x0), FLOAT(52.44999694824219), UNDEF(0x0), FLOAT(-335.6719970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(56.92900085449219), UNDEF(0x0), FLOAT(52.68199157714844), UNDEF(0x0), FLOAT(-336.77197265625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'cvis3_c0334', UNDEF(0x0), INT(1100), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(56.41499328613281), UNDEF(0x0), FLOAT(52.46199035644531), UNDEF(0x0), FLOAT(-336.2919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.445999145507812), UNDEF(0x0), FLOAT(-67.28598022460938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9519996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1110000610351562), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31503), UNDEF(0x0), "Why don't we return to the Blacklight District once", UNDEF(0x0), INT(10), UNDEF(0x0), "we've gathered what was left behind?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(31381), UNDEF(0x0), 'Should you still feel indebted to me, you are welcome', UNDEF(0x0), INT(10), UNDEF(0x0), 'to repay me with information.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_24_01

    CallFunction("EVENT_BEGIN", [INT(251)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.81298828125), FLOAT(51.33099365234375), FLOAT(-327.9189453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(57.15299987792969), FLOAT(51.58399963378906), FLOAT(-324.8409423828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3chapter01__21', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3chapter01__22', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'battle/cr5113_10_1', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle/cr5113_10_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'battle/atk_chr5117_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'battle/cr0334_10_1', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'battle/cr5113_10_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'event/ev3chapter01__23', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(160), '', '', INT(0)])
    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon3013_c00', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon0317', INT(0)])
    CallFunction("chr_create", [INT(40503), '', 'mon0317', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(160), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40503), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(64), INT(8)])
    Command("SetAnimation", [INT(40501), INT(3), 'AniStealthMode', INT(0)])
    Command("SetAnimation", [INT(40502), INT(2), 'AniEvBtlKnockDown', INT(0)])
    Command("SetAnimation", [INT(40503), INT(2), 'AniEvBtlKnockDown', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40502), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40503), FLOAT(1.0), INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("PARTY_SETARM", [INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(6), '#E[9]#M[H]#B_0'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(62), INT(3), 'AniAttachEQU0329Megane'])
    CallFunction("CHR_ERASE", [INT(62)])
    CallFunction("CHR_ERASE", [INT(160)])
    CallFunction("CHR_SETARM", [INT(62), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(160), INT(0), FLOAT(1.0)])
    CallFunction("chr_create_joint_controller", [INT(160), 'RightArm'])
    CallFunction("chr_create_joint_controller", [INT(160), 'LeftArm'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(60.70799255371094), FLOAT(51.0260009765625), FLOAT(-339.3779296875), FLOAT(153.947998046875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(61.48399353027344), FLOAT(51.0260009765625), FLOAT(-329.7149658203125), FLOAT(311.8280029296875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(67.822998046875), FLOAT(51.02699279785156), FLOAT(-329.9549560546875), FLOAT(39.62699890136719)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(67.28500366210938), FLOAT(51.0260009765625), FLOAT(-332.822998046875), FLOAT(25.828994750976562)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(64.2139892578125), FLOAT(51.0260009765625), FLOAT(-339.48291015625), FLOAT(181.11700439453125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(61.06199645996094), FLOAT(51.0260009765625), FLOAT(-331.001953125), FLOAT(333.947998046875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(62.37098693847656), FLOAT(51.04100036621094), FLOAT(-337.1109619140625), FLOAT(168.948974609375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(67.65899658203125), FLOAT(51.03199768066406), FLOAT(-339.740966796875), FLOAT(205.864990234375)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(63.73399353027344), FLOAT(52.60198974609375), FLOAT(-333.4339599609375), FLOAT(180.1099853515625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(52.18798828125), FLOAT(51.0), FLOAT(-324.7169189453125), FLOAT(142.95697021484375)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(55.86799621582031), FLOAT(51.0), FLOAT(-318.68701171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(64.1719970703125), FLOAT(51.08000183105469), FLOAT(-344.4630126953125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(69.6099853515625), FLOAT(51.069000244140625), FLOAT(-327.6439208984375), FLOAT(222.95599365234375)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(59.3179931640625), FLOAT(51.06700134277344), FLOAT(-327.3419189453125), FLOAT(149.552001953125)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(64.17498779296875), FLOAT(53.97099304199219), FLOAT(-343.0889892578125), INT(0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(64.17498779296875), FLOAT(53.97099304199219), FLOAT(-343.0889892578125), INT(0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(64.17498779296875), FLOAT(53.97099304199219), FLOAT(-343.0889892578125), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(64.17498779296875), FLOAT(53.97099304199219), FLOAT(-343.0889892578125), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(40503), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(40502), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(40502), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(59.756988525390625), FLOAT(51.9119873046875), FLOAT(-330.77490234375), INT(5), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36600)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-4.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_rim_power", [INT(40502), INT(2), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40502), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40502), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0), INT(0)])
    CallFunction("wait_f", [INT(1)])
    CallFunction("wait_f", [INT(10)])
    CallFunction("wait_f", [INT(1)])
    CallFunction("chr_set_rim_power", [INT(40502), INT(7), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(40502), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40502), FLOAT(0.0), FLOAT(0.5), INT(3)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(12), INT(-2), INT(40502), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', or1(INT(3), INT(256))])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_set_rim_power", [INT(40503), INT(2), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40503), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40503), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0), INT(0)])
    CallFunction("wait_f", [INT(1)])
    CallFunction("wait_f", [INT(10)])
    CallFunction("wait_f", [INT(1)])
    CallFunction("chr_set_rim_power", [INT(40503), INT(7), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(40503), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40503), FLOAT(0.0), FLOAT(0.5), INT(3)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(12), INT(-2), INT(40503), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', or1(INT(3), INT(256))])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("screen_dof_set_focus_chr", [INT(40501), '', INT(0), INT(0), INT(0), INT(1), FLOAT(1.0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.46699523925781), FLOAT(52.42298889160156), FLOAT(-337.0718994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.457000732421875), FLOAT(3.545999526977539), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0479998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(3.3219995498657227), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(10), '<#E[8#120w6[autoE6]]#M_2#B_0>', INT(11), INT(31357), 'Qual é a dessa coisa?! Ugh. Vamos lá, pessoal. Só', INT(10), 'precisamos manter a pressão!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.47799682617188), FLOAT(53.65599060058594), FLOAT(-343.8759765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.66299819946289), FLOAT(-147.053955078125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.673999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.406999588012695), INT(6), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', INT(11), INT(31358), 'Certo. Se agirmos em uníssono, podemos...'])
    CallFunction("wait", [INT(2)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("sound_play_se", [INT(41542), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(60.7239990234375), FLOAT(52.59098815917969), FLOAT(-339.5389404296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.097000122070312), FLOAT(-58.813995361328125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0789999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[1]#M[G+8]#B_0>', INT(11), INT(31359), '...?!'])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(64.2559814453125), FLOAT(52.53399658203125), FLOAT(-339.4649658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.097000122070312), FLOAT(16.90599822998047), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2719998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(31360), '<S4>Não!'])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.01498413085938), FLOAT(53.25999450683594), FLOAT(-343.1029052734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.822998046875), FLOAT(152.94598388671875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.717998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(26.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.428997039794922), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-20.0), FLOAT(-60.0), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42010), FLOAT(-8.0), FLOAT(0.5), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(0.0), FLOAT(0.04999999701976776), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("set_game_speed", [FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), INT(1), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(60.87300109863281), FLOAT(52.584991455078125), FLOAT(-339.5029296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.496997833251953), FLOAT(26.26599884033203), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9889998435974121), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0269999504089355), FLOAT(0.19999998807907104), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.099998474121094), FLOAT(0.19999998807907104), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(0), '#L[#70s7]#G[#70s3]#M[#70s8+5]#B_0#S_1'])
    CallFunction("chr_face", [INT(10), '#L[#70s7]#G[#70s7]#M_2#B_0#S_1'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(58.52398681640625), FLOAT(51.02799987792969), FLOAT(-333.6649169921875), FLOAT(38.342987060546875)])
    CallFunction("chr_update", [INT(40501)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.28599548339844), FLOAT(52.636993408203125), FLOAT(-330.491943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.638999938964844), FLOAT(-134.40899658203125), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5069999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.279998779296875), FLOAT(52.52899169921875), FLOAT(-330.3330078125), FLOAT(0.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.36199951171875), FLOAT(0.5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), FLOAT(0.5), INT(2), INT(-1)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("screen_blur_set_camera", [INT(400), FLOAT(0.8999998569488525), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(1.0), FLOAT(0.04999999701976776), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("set_game_speed", [FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlAttack1', INT(-1), FLOAT(0.9499998092651367)])
    CallFunction("chr_face", [INT(2), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(4), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(3), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(2), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(4), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(3), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(6), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(6), INT(40501), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.52198791503906), FLOAT(53.102996826171875), FLOAT(-332.802001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.196998596191406), FLOAT(-93.74099731445312), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.3639984130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(1), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41083), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_turn_to", [INT(64), FLOAT(269.739013671875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(256.9149169921875), FLOAT(230.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(4), '<#L[#70s7]#G[#70s4]#M[#70s8+5]#B_0#S_1>', INT(11), INT(31361), 'Hã?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(61.006988525390625), FLOAT(52.33599853515625), FLOAT(-330.7139892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.962997436523438), FLOAT(38.57899475097656), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1449999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.962997436523438), FLOAT(38.57899475097656), FLOAT(6.0), INT(1), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2869997024536133), INT(1), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(22.099998474121094), INT(1), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(2.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(0), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(10), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(312.5289306640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(306.6329345703125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(296.5289306640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(300.8629150390625), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEv34505'])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(2), FLOAT(0.5), INT(0)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(220.95794677734375), FLOAT(170.0), INT(2), INT(3)])
    CallFunction("chr_stop_turn", [INT(3)])
    CallFunction("chr_move_to", [INT(3), FLOAT(62.48799133300781), FLOAT(51.02699279785156), FLOAT(-331.5458984375), multiply(FLOAT(4.0), FLOAT(1.299999713897705)), INT(3), INT(0)])
    Command("Cmd_text_06", [INT(6), '<#L[#70s7]#G[#70s4]#M[#70sH]#B_0#S_1>', INT(11), INT(31362), '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#L[#70s7]#G[#70s3]#M[#70sF]#B_0#S_1>', INT(11), INT(31363), '...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.20799255371094), FLOAT(52.62998962402344), FLOAT(-331.159912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.63699722290039), FLOAT(-119.18099975585938), FLOAT(6.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.154998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.699996948242188), FLOAT(0.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(3), '<#L[#70s7]#G[#70s6]#M[#70sF]#B_0#S_1>', INT(11), INT(31364), '(Merda, merda, MERDA!)'])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("camera_lookat", [FLOAT(65.54998779296875), FLOAT(52.15699768066406), FLOAT(-330.5489501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.762998580932617), FLOAT(73.01898193359375), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5920000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.399993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.762998580932617), FLOAT(73.01898193359375), FLOAT(8.0), FLOAT(0.19999998807907104), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.25), FLOAT(0.19999998807907104), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.899993896484375), FLOAT(0.19999998807907104), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42010), INT(2)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(64.96197509765625), FLOAT(51.0260009765625), FLOAT(-330.8070068359375), FLOAT(265.364990234375)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_display_name", [INT(62), 'Voz de Mulher'])
    Command("Cmd_text_06", [INT(62), '<#E_6#M_2#B_0>', INT(11), INT(31365), 'Acho que não!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62), ''])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("camera_lookat", [FLOAT(58.266998291015625), FLOAT(54.14698791503906), FLOAT(-334.3948974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.156997680664062), FLOAT(-147.1409912109375), FLOAT(8.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.631999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.326000213623047), INT(3), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlAttack1', INT(0), FLOAT(0.8999998569488525)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40501), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40501), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(502), INT(128), FLOAT(0.34999990463256836), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(502), INT(62), INT(0), INT(1), INT(0), INT(-10), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-6.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(42031), FLOAT(2.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(40501), FLOAT(0.5), FLOAT(0.5), INT(2)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlDamage', FLOAT(0.5), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40501), INT(3), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(503), INT(40501), INT(0), FLOAT(2.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_stop_se", [INT(42031), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41051), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(503), INT(40501), INT(0), FLOAT(2.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41146), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(503), INT(40501), INT(0), FLOAT(2.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_E#M_2#B_0'])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL02'])
    CallFunction("chr_set_animeclip_frame", [INT(40501), INT(10), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(40501), INT(15), INT(0)])
    CallFunction("sound_play_se", [INT(41083), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_jump_to", [INT(40501), FLOAT(53.91600036621094), FLOAT(51.0), FLOAT(-339.489990234375), FLOAT(0.5), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_stealth", [INT(40501), FLOAT(0.7999999523162842), FLOAT(0.5), INT(3)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL03'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(53.542999267578125), FLOAT(54.016998291015625), FLOAT(-338.701904296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.196998596191406), FLOAT(143.77899169921875), FLOAT(10.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.822999954223633), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWait'])
    CallFunction("sound_play_se", [INT(41566), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlAttack3'])
    CallFunction("chr_set_animeclip_frame", [INT(40501), INT(5), INT(0)])
    CallFunction("chr_turn_to", [INT(40501), FLOAT(351.1129150390625), FLOAT(120.0), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("SOUND_PLAY_BGM", [INT(549), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("CHR_SHOW", [INT(160)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvCraft01_01'])
    CallFunction("chr_set_display_name", [INT(160), 'Voz Selvagem'])
    Command("Cmd_text_06", [INT(160), '<#E_2#M_2#B_0>', INT(11), INT(31366), 'Silêncio, gui.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(160), ''])
    CallFunction("camera_lookat", [FLOAT(54.3389892578125), FLOAT(52.470001220703125), FLOAT(-338.072998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.995994567871094), FLOAT(-150.781005859375), FLOAT(-10.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.883999824523926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.82798767089844), FLOAT(51.82899475097656), FLOAT(-337.876953125), INT(1), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.542999267578125), FLOAT(-144.843994140625), FLOAT(-10.0), INT(1), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4729995727539062), INT(1), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(60.70799255371094), FLOAT(51.02799987792969), FLOAT(-339.3779296875), FLOAT(275.0009765625)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(64.2139892578125), FLOAT(51.0260009765625), FLOAT(-339.48291015625), FLOAT(274.3389892578125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(62.37098693847656), FLOAT(51.04100036621094), FLOAT(-337.1109619140625), FLOAT(262.430908203125)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(67.65899658203125), FLOAT(51.03399658203125), FLOAT(-339.740966796875), FLOAT(279.5928955078125)])
    CallFunction("CHR_PLAY_BTL_WAIT_ADD", [INT(160), FLOAT(0.19999998807907104), FLOAT(0.04999999701976776), INT(2)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(57.03099060058594), FLOAT(51.0), FLOAT(-323.9219970703125), FLOAT(175.17498779296875)])
    CallFunction("PARTY_LOOK_CHR", [INT(160), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(-2), INT(160), INT(0), INT(1), FLOAT(0.6999998092651367), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Game_Point', INT(3)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(2.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvCraft01_02'])
    CallFunction("chr_move_to", [INT(160), FLOAT(53.756988525390625), FLOAT(51.0), FLOAT(-337.220947265625), FLOAT(60.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(160), INT(0), FLOAT(0.04999999701976776)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.51799011230469), FLOAT(52.12300109863281), FLOAT(-337.60791015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.256999969482422), FLOAT(-8.003997802734375), FLOAT(-10.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6710000038146973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8169999122619629), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvCraft01_03'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(53.80699157714844), FLOAT(52.326995849609375), FLOAT(-337.677001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.14299774169922), FLOAT(174.71600341796875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.109999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.226999282836914), FLOAT(0.2999999523162842), INT(1), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(0.2999999523162842), INT(1), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvCraft01_04', INT(-1), FLOAT(0.9499998092651367)])
    CallFunction("chr_set_joint_rot", [INT(160), 'RightArm', INT(0), INT(40), INT(0), INT(0), FLOAT(0.1499999761581421), INT(1)])
    CallFunction("chr_set_joint_rot", [INT(160), 'LeftArm', INT(0), INT(-40), INT(0), INT(0), FLOAT(0.1499999761581421), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(160), INT(4), INT(0)])
    CallFunction("camera_distance", [FLOAT(3.226999282836914), INT(2), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(2), INT(2), INT(-1)])
    CallFunction("set_game_speed", [FLOAT(0.3999999761581421), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(300), FLOAT(0.8999998569488525), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3006), INT(-2), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(160), FLOAT(0.0), FLOAT(1.5190000534057617), FLOAT(0.9700000286102295), FLOAT(20.0), FLOAT(180.0), FLOAT(0.0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(1.0), '', INT(3)])
    CallFunction("chr_set_stealth", [INT(40501), FLOAT(0.3999999761581421), FLOAT(0.5), INT(2)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlDamage', INT(-1), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41109), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_jump_to", [INT(40501), FLOAT(54.822998046875), FLOAT(51.0), FLOAT(-345.2939453125), FLOAT(0.5999999046325684), FLOAT(9.799999237060547), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(0.0), FLOAT(0.04999999701976776), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(64.50399780273438), FLOAT(52.1929931640625), FLOAT(-346.450927734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.36299991607666), FLOAT(-51.654998779296875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.781997680664062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(160), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_set_flag", [INT(62), INT(8)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(39.233001708984375), FLOAT(62.94999694824219), FLOAT(-314.387939453125), FLOAT(135.23297119140625)])
    CallFunction("chr_set_joint_rot", [INT(160), 'RightArm', INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), INT(3)])
    CallFunction("chr_set_joint_rot", [INT(160), 'LeftArm', INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), INT(3)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvArmed', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(160), INT(3), INT(0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(67.81399536132812), FLOAT(51.0), FLOAT(-350.43896484375), FLOAT(312.68896484375)])
    CallFunction("chr_update", [INT(40501)])
    CallFunction("chr_set_stealth", [INT(40501), FLOAT(0.7999999523162842), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlWeakDamage', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40501), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(1.0), FLOAT(0.04999999701976776), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(160), INT(40501), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(64), FLOAT(167.0169677734375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(0), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(40501), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(151.11297607421875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(163.20098876953125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(185.7259521484375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(192.9639892578125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(180.5379638671875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_set_display_name", [INT(160), 'Homem Tatuado'])
    Command("Cmd_text_06", [INT(160), '<#E_6#M_2#B_0>', INT(11), INT(31367), 'Tch.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(160), ''])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(39.29998779296875), FLOAT(64.11898803710938), FLOAT(-314.762939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(40.53199768066406), FLOAT(63.9639892578125), FLOAT(-314.47998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(39.26799011230469), FLOAT(64.28997802734375), FLOAT(-314.4189453125), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_turn_to", [INT(160), FLOAT(131.657958984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(231.0489501953125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("CHR_SHOW", [INT(62)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvCraft01_02', INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(62), INT(12), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(62), INT(10), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(502), INT(128), FLOAT(0.75), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(502), INT(62), INT(0), INT(1), INT(0), INT(20), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(42031), FLOAT(2.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(62), INT(36), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(62), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', INT(3)])
    CallFunction("sound_stop_se", [INT(42031), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41122), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41330), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41544), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_look_chr", [INT(62), INT(40501), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(62), 'Mulher Mascarada'])
    Command("Cmd_text_06", [INT(62), '<#E_2#M_2#B_0>', INT(11), INT(31368), 'Ele está desviando dos nossos ataques como antes...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62), ''])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvBtlFrontStep'])
    CallFunction("chr_jump_to", [INT(62), FLOAT(56.48199462890625), FLOAT(51.02899169921875), FLOAT(-335.6708984375), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(62), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(59.688995361328125), FLOAT(52.04399108886719), FLOAT(-333.8079833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.602999687194824), FLOAT(58.194000244140625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.778999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(10), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B[3]'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvSCraft00_01', INT(0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(53.9169921875), FLOAT(54.44499206542969), FLOAT(-332.513916015625), FLOAT(140.906005859375)])
    CallFunction("chr_move_to", [INT(62), FLOAT(56.38398742675781), FLOAT(51.02899169921875), FLOAT(-335.5509033203125), FLOAT(25.0), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(160), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41111), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', INT(11), INT(31369), 'É você...'])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvSCraft00_09', FLOAT(0.7999999523162842)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(62), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(62.308990478515625), FLOAT(52.43699645996094), FLOAT(-337.218994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.322999954223633), FLOAT(110.11398315429688), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0379996299743652), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(10), '<#E_E#M_2#B_0>', INT(11), INT(31370), 'Rix... Digo, Yin?!'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(10), '#L[17]#G[4]#M_2#B[07]'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(10), '#E[998[autoE8]]#M_2#B[000[autoB0]]'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(60.572998046875), FLOAT(52.56098937988281), FLOAT(-339.4630126953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.92300033569336), FLOAT(-39.605987548828125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0709996223449707), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(60.623992919921875), FLOAT(52.56098937988281), FLOAT(-339.4208984375), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B[3]>', INT(11), INT(31371), 'Que diabos você tá fazendo aqui?'])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_face", [INT(0), '#E[36[autoE6]]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(67.3389892578125), FLOAT(52.709991455078125), FLOAT(-349.4769287109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(65.60800170898438), FLOAT(51.19099426269531), FLOAT(-345.407958984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(66.84298706054688), FLOAT(53.52398681640625), FLOAT(-349.656005859375), INT(2), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(10), INT(40501), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41565), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlWeakEnd', INT(-1), FLOAT(0.7999999523162842)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(66.9219970703125), FLOAT(53.98500061035156), FLOAT(-349.56298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.430000305175781), FLOAT(143.47296142578125), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.72499942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.192999839782715), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(40501), INT(16)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(507), INT(40501), FLOAT(-0.19999998807907104), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(508), INT(40501), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(3)])
    CallFunction("sound_play_se", [INT(41569), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(0.0), FLOAT(0.04999999701976776), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(65.64898681640625), FLOAT(52.305999755859375), FLOAT(-339.2259521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.20999997854232788), FLOAT(-65.12698364257812), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.256999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E[9]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(62), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(160), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(219.583984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(55.58799743652344), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(98.81900024414062), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(346.7999267578125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(16.9219970703125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(96.135986328125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(62), FLOAT(81.7769775390625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(160), FLOAT(247.906982421875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(-50), FLOAT(0.19999998807907104)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("camera_lookat", [FLOAT(64.22698974609375), FLOAT(51.77299499511719), FLOAT(-334.0570068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.589996337890625), FLOAT(-132.0469970703125), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.646995544433594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.149993896484375), FLOAT(-146.08697509765625), FLOAT(2.0), INT(10), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("sound_set_voice_volume", [INT(2), FLOAT(6.0), FLOAT(0.19999998807907104)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(2), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(60.99299621582031), FLOAT(52.5469970703125), FLOAT(-339.5830078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.309999465942383), FLOAT(84.03298950195312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5409998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_AROUND_R", [INT(11), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_stop_animeclip", [INT(160), INT(2), INT(0)])
    CallFunction("chr_set_animeclip_weight", [INT(160), FLOAT(0.0), FLOAT(0.5), INT(2)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(64.15597534179688), FLOAT(51.0260009765625), FLOAT(-339.2919921875), FLOAT(163.20098876953125)])
    CallFunction("mes_set_auto", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', INT(11), INT(31372), '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B_0>', INT(11), INT(31373), 'Ele... parece ter desaparecido...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', INT(11), INT(31374), 'Parece ser o caso, mas não podemos nos dar ao luxo de', INT(10), 'baixar a guarda ainda.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_rot", [INT(4), INT(0), FLOAT(-74.65499877929688), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(6), FLOAT(0.5)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm', FLOAT(0.6999998092651367)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(6), INT(3), INT(0)])
    Command("SetAnimation", [INT(4), INT(3), 'AniDetachWeapon'])
    CallFunction("chr_move_to", [INT(4), FLOAT(62.29798889160156), FLOAT(51.0260009765625), FLOAT(-331.48193359375), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.12300109863281), FLOAT(52.417999267578125), FLOAT(-331.02197265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(60.261993408203125), FLOAT(52.631988525390625), FLOAT(-330.1109619140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.20899963378906), FLOAT(52.47898864746094), FLOAT(-330.9329833984375), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_turn_to", [INT(64), FLOAT(311.596923828125), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', INT(11), INT(31375), 'Risette, você está bem?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(6), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(0), INT(6), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(3), INT(6), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(10), INT(6), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(11), INT(6), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(5), INT(6), FLOAT(0.5999999046325684)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(195.53399658203125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(325.5069580078125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(341.1689453125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(4.246999740600586), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(350.458984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(269.0089111328125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(6), INT(4), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(6), '<#E_8#M_0#B_0>', INT(11), INT(31376), 'Sim, estou bem. Obrigada por antes, Srta.', INT(10), 'Al-Fayed.'])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_face", [INT(6), '#E[998[autoE8]]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(6), INT(2), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_wait_turn", [INT(2)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.605987548828125), FLOAT(52.261993408203125), FLOAT(-329.7550048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.789999008178711), FLOAT(31.834999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2699995040893555), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_0#B_0>', INT(11), INT(31377), 'Claro! M-Mas... o que foi aquilo agora há pouco?'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(2), '#E[998[autoE8]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(40501), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.97097778320312), FLOAT(52.55198669433594), FLOAT(-330.8099365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.009998321533203), FLOAT(48.91499328613281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1039996147155762), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(62), '#E_0#M_A#B_0'])
    CallFunction("chr_set_pos", [INT(62), FLOAT(56.2449951171875), FLOAT(51.02899169921875), FLOAT(-335.740966796875), FLOAT(61.149993896484375)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(56.88999938964844), FLOAT(51.05299377441406), FLOAT(-336.803955078125), FLOAT(56.072998046875)])
    CallFunction("chr_look_chr", [INT(62), INT(3), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(160), INT(3), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(160), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(3), '<#E[3#100w2[autoE2]]#M_2#B_0>', INT(11), INT(31378), 'Droga. Eu NÃO gosto da ideia de te dever uma.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("SOUND_PLAY_BGM", [INT(563), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(57.57798767089844), FLOAT(52.11299133300781), FLOAT(-336.364013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(54.71299743652344), FLOAT(51.813995361328125), FLOAT(-339.929931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(57.2969970703125), FLOAT(52.352996826171875), FLOAT(-336.1549072265625), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("PARTY_LOOK_CHR", [INT(160), FLOAT(0.5), FLOAT(0.0)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvUdegumi'])
    CallFunction("chr_set_display_name", [INT(160), 'Homem Tatuado'])
    Command("Cmd_text_06", [INT(160), '<#E_2#M_2#B_0>', INT(11), INT(31379), 'Não precisa se preocupar. Não agi pelo desejo de', INT(10), 'tirá-lo das garras da morte, mas apenas para enfiar', INT(10), 'meu punho no meu inimigo. Só isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(160), ''])
    CallFunction("chr_set_display_name", [INT(62), 'Mulher Mascarada'])
    Command("Cmd_text_06", [INT(62), '<#L_0#G[2]#M_A#B_0>', INT(11), INT(31380), 'Bem, eu, por exemplo, estou aliviada que todos vocês estão', INT(10), 'sãos e salvos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62), ''])
    CallFunction("chr_face", [INT(62), '#E[1]#M_A#B_0'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvSian'])
    CallFunction("wait", [INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(56.243988037109375), FLOAT(52.425994873046875), FLOAT(-335.6319580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.0839996337890625), FLOAT(-96.68899536132812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0909996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(56.24699401855469), FLOAT(52.425994873046875), FLOAT(-335.658935546875), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(62), INT(3), 'AniDetachEQU0329Megane'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvSianEnd', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62), FLOAT(0.19999998807907104), INT(1)])
    CallFunction("sound_play_se", [INT(41033), FLOAT(-5.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(62), '#E_0#M_A#B_0'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("game_unlock_timely_words", [INT(558)])
    CallFunction("game_unlock_timely_words", [INT(576)])
    CallFunction("game_unlock_timely_words", [INT(89)])
    CallFunction("game_unlock_timely_words", [INT(125)])
    CallFunction("ui_chr_name_visual", [INT(0), 'cvis3_c5113_01', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(56.977996826171875), FLOAT(52.623992919921875), FLOAT(-336.7908935546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(57.39599609375), FLOAT(52.44999694824219), FLOAT(-335.6719970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(56.92900085449219), FLOAT(52.68199157714844), FLOAT(-336.77197265625), INT(5), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_chr_name_visual", [INT(1), 'cvis3_c0334', INT(1100), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(56.41499328613281), FLOAT(52.46199035644531), FLOAT(-336.2919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.445999145507812), FLOAT(-67.28598022460938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9519996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1110000610351562), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(62), '<#L_0#G[2]#M_A#B_0>', INT(11), INT(31503), 'Por que não voltamos ao Distrito Blacklight assim que', INT(10), 'recolhermos o que foi deixado para trás?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(160), '<#E_2#M_A#B_0>', INT(11), INT(31381), 'Caso você ainda se sinta em dívida comigo, fique à vontade', INT(10), 'para me pagar com informações.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39abb
    set_current_function("EV_01_24_01_END")
    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_24_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39adf
    set_current_function("QST221_09_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(7449), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.66199493408203), UNDEF(0x0), FLOAT(53.19999694824219), UNDEF(0x0), FLOAT(-7.727998733520508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.055999755859375), UNDEF(0x0), FLOAT(154.490966796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.679998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-19.983993530273438), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-6.180999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-19.183998107910156), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-6.118999481201172), UNDEF(0x0), FLOAT(173.333984375), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36600), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '<KR>Oof. This place gives me the creeps at night.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Yeah. Coupled that with the sound of water, and this', UNDEF(0x0), INT(10), UNDEF(0x0), "place gives off a real 'test of courage' vibe.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<KR>This scent... Looks like our guess was right on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the mira.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>I can sense those monsters in the depths.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), "<KR>By 'those monsters,' you don't mean...?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<KR>Nah, I don't think these ones are all that tough.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>They're on the level of what we saw before. Though", UNDEF(0x0), INT(10), UNDEF(0x0), "it's only the two of us, so don't let your guard down.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>That goes without saying.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Honestly, I'm more worried about Gabriella than us,", UNDEF(0x0), INT(10), UNDEF(0x0), 'with her being alone down here.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>I get'cha. Then let's go find her.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.11499786376953), UNDEF(0x0), FLOAT(53.43998718261719), UNDEF(0x0), FLOAT(-6.345998764038086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.810998916625977), UNDEF(0x0), FLOAT(-42.26799011230469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2339997291564941), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHold', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M[2]#B_0>', UNDEF(0x0), '(Hmm. Maybe I should call in a favor, just to have a', UNDEF(0x0), INT(10), UNDEF(0x0), "li'l insurance.)", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QST221_09_00

    CallFunction("EVENT_BEGIN", [INT(7449)])
    CallFunction("camera_lookat", [FLOAT(-19.66199493408203), FLOAT(53.19999694824219), FLOAT(-7.727998733520508), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.055999755859375), FLOAT(154.490966796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.679998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-19.983993530273438), FLOAT(52.0), FLOAT(-6.180999755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-19.183998107910156), FLOAT(52.0), FLOAT(-6.118999481201172), FLOAT(173.333984375)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(100.0), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_NO", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_A#B_0>', '<KR>Uf. Esse lugar me dá arrepios à noite.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<KR>É. Junte isso com o som da água, e este', INT(10), "lugar passa uma vibe real de 'teste de coragem'."])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<KR>Esse cheiro... Parece que nosso palpite foi na', INT(10), 'mosca.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<KR>Consigo sentir aqueles monstros nas profundezas.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E[E]#M_2#B_0>', "<KR>Quando diz 'aqueles monstros', você não quer dizer...?"])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<KR>Nah, não acho que esses sejam tão durões assim.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<KR>Estão no nível do que vimos antes. Embora', INT(10), 'sejamos só nós dois, então não baixe a guarda.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '<KR>Isso nem precisa falar.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '<KR>Honestamente, estou mais preocupado com a Gabriella ', INT(10), 'do que conosco, com ela estando sozinha aqui embaixo.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<KR>Tô ligado. Então vamos encontrá-la.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-20.11499786376953), FLOAT(53.43998718261719), FLOAT(-6.345998764038086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.810998916625977), FLOAT(-42.26799011230469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2339997291564941), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(0)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneHold'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M[2]#B_0>', '(Hmm. Talvez eu devesse cobrar um favor, só pra ter uma', INT(10), 'pequena garantia.)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_turn_to_chr", [INT(1), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_turn", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3a361
    set_current_function("QST221_09_00_END")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-19.983993530273438), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(-7.5839996337890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QST221_09_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-19.983993530273438), FLOAT(52.0), FLOAT(-7.5839996337890625), FLOAT(180.0)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3a3d9
    set_current_function("QST221_10_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(7450), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.91099548339844), UNDEF(0x0), FLOAT(41.183990478515625), UNDEF(0x0), FLOAT(-82.51300048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5149993896484375), UNDEF(0x0), FLOAT(172.20196533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.913999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'system/e_factor_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'system/e_factor_levelmax', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'system/e_factor_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle/cr0305_40_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/evgun001', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0043', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0791', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0791', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0791', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0791_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0791_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0791_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0765', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0765', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0765', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0765', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.74198913574219), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.20199584960938), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.83799743652344), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.94699096679688), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(63.78599548339844), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-80.448974609375), UNDEF(0x0), FLOAT(340.409912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(61.35899353027344), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-80.91497802734375), UNDEF(0x0), FLOAT(99.98199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(63.709991455078125), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-99.41998291015625), UNDEF(0x0), FLOAT(359.9959716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(62.70899963378906), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-98.26699829101562), UNDEF(0x0), FLOAT(356.930908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(64.47799682617188), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.99298095703125), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(61.02299499511719), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.26998901367188), UNDEF(0x0), FLOAT(1.4549999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(65.70999145507812), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.2509765625), UNDEF(0x0), FLOAT(1.4549999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(62.90998840332031), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-79.25), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(62.334991455078125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-78.21600341796875), UNDEF(0x0), FLOAT(238.25299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(63.886993408203125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-78.94998168945312), UNDEF(0x0), FLOAT(97.78799438476562), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(66.13699340820312), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-80.12698364257812), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(63.83000183105469), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-81.91000366210938), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(67.6719970703125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-82.12100219726562), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(65.56298828125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.21298217773438), UNDEF(0x0), FLOAT(184.532958984375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(500), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(504), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(505), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(506), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(507), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(508), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(509), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(510), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(511), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(512), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(513), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.8179931640625), UNDEF(0x0), FLOAT(41.183990478515625), UNDEF(0x0), FLOAT(-82.50799560546875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5149993896484375), UNDEF(0x0), FLOAT(172.20196533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.913999557495117), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.74198913574219), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.0579833984375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.97698974609375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.47299194335938), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36600), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Tch. I'm getting nowhere with these punks. At this", UNDEF(0x0), INT(10), UNDEF(0x0), "rate, the trail's gonna go cold.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), 'Gabriella!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Well, well. Looks like you've caught quite the haul.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.60699462890625), UNDEF(0x0), FLOAT(40.959991455078125), UNDEF(0x0), FLOAT(-81.35198974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.305999755859375), UNDEF(0x0), FLOAT(24.183998107910156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.964999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.81599426269531), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.08999633789062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(63.20899963378906), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.10897827148438), UNDEF(0x0), FLOAT(12.088996887207031), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(63.5419921875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-80.48199462890625), UNDEF(0x0), FLOAT(180.47198486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>Huh? What are you two doing here? Oh. The', UNDEF(0x0), INT(10), UNDEF(0x0), "kingpin sent you to check up on me, didn't she?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.72698974609375), UNDEF(0x0), FLOAT(40.4119873046875), UNDEF(0x0), FLOAT(-78.88897705078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.527000427246094), UNDEF(0x0), FLOAT(17.40099334716797), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4739999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.1619873046875), UNDEF(0x0), FLOAT(40.4119873046875), UNDEF(0x0), FLOAT(-78.98098754882812), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.527000427246094), UNDEF(0x0), FLOAT(17.40099334716797), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4739999771118164), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>As you said, I've gathered the last of those who", UNDEF(0x0), INT(10), UNDEF(0x0), 'raided us.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<KR>I figured there'd be a few stragglers who'd try to", UNDEF(0x0), INT(10), UNDEF(0x0), 'regroup somewhere.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.95399475097656), UNDEF(0x0), FLOAT(41.02799987792969), UNDEF(0x0), FLOAT(-81.4219970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.468997955322266), UNDEF(0x0), FLOAT(28.339996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4319992065429688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Also, I spotted a member of an elite jaeger corps who', UNDEF(0x0), INT(10), UNDEF(0x0), "didn't take part in the raid, and I—", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11127), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Wait, back up. What's this about elite jaegers?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.55499267578125), UNDEF(0x0), FLOAT(41.3909912109375), UNDEF(0x0), FLOAT(-80.53399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.544998168945312), UNDEF(0x0), FLOAT(7.015998840332031), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9419999122619629), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), "They're a whole other breed of dangerous compared", UNDEF(0x0), INT(10), UNDEF(0x0), 'to these small-fry hoodlums.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'It was only a single member, and I only caught a brief', UNDEF(0x0), INT(10), UNDEF(0x0), 'glimpse of him...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'But if any snake-in-the-grass threat like that dares to', UNDEF(0x0), INT(10), UNDEF(0x0), "poke its head out, I'll be right there to stomp on it.", UNDEF(0x0), INT(10), UNDEF(0x0), "For Yota's sake.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.41899108886719), UNDEF(0x0), FLOAT(41.233001708984375), UNDEF(0x0), FLOAT(-81.23098754882812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.720998764038086), UNDEF(0x0), FLOAT(161.99200439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9829998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(63.092987060546875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.10897827148438), UNDEF(0x0), FLOAT(12.088996887207031), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[G]#M_0#B_0>', UNDEF(0x0), "<K>Ahaha... That's so very like you, Gabriella.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>Guessing said snake in the grass slithered away, then.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), '<KR>Yeah, he took off with his tail between his legs. I was', UNDEF(0x0), INT(10), UNDEF(0x0), 'hoping to pry some info out of him, but—', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.5889892578125), UNDEF(0x0), FLOAT(42.51399230957031), UNDEF(0x0), FLOAT(-81.6409912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.197998046875), UNDEF(0x0), FLOAT(165.2049560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.522998809814453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(64.78598022460938), UNDEF(0x0), FLOAT(47.5889892578125), UNDEF(0x0), FLOAT(-78.593994140625), UNDEF(0x0), FLOAT(184.532958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.99598693847656), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.08999633789062), UNDEF(0x0), FLOAT(12.088996887207031), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), '<K>Above us!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.18197631835938), UNDEF(0x0), FLOAT(40.55999755859375), UNDEF(0x0), FLOAT(-82.05099487304688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.875999450683594), UNDEF(0x0), FLOAT(15.484996795654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.506999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.46099853515625), UNDEF(0x0), FLOAT(41.62098693847656), UNDEF(0x0), FLOAT(-82.2919921875), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.955997467041016), UNDEF(0x0), FLOAT(20.165000915527344), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.021999359130859), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(64.74899291992188), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.58999633789062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(63.94200134277344), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.5579833984375), UNDEF(0x0), FLOAT(12.088996887207031), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(60.50299072265625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.635986328125), UNDEF(0x0), FLOAT(180.47198486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(64.13198852539062), UNDEF(0x0), FLOAT(43.688995361328125), UNDEF(0x0), FLOAT(-81.47897338867188), UNDEF(0x0), FLOAT(184.532958984375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(64.74899291992188), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-86.29998779296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(63.94200134277344), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-86.26898193359375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(64.13198852539062), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-81.47897338867188), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.58099365234375), UNDEF(0x0), FLOAT(40.822998046875), UNDEF(0x0), FLOAT(-84.18197631835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.38299989700317383), UNDEF(0x0), FLOAT(-120.01300048828125), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.087997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.38800048828125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-88.25198364257812), UNDEF(0x0), FLOAT(345.5299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.295989990234375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-88.11798095703125), UNDEF(0x0), FLOAT(12.088996887207031), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(59.58099365234375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.20797729492188), UNDEF(0x0), FLOAT(44.12300109863281), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30165', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(239.89398193359375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_6#M[F]#B_0>', UNDEF(0x0), '<K>Shit!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11127), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>Gabriella!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(42043), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(42044), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.01199340820312), UNDEF(0x0), FLOAT(41.98899841308594), UNDEF(0x0), FLOAT(-81.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.79999542236328), UNDEF(0x0), FLOAT(30.712997436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6110000610351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(42043), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(42044), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '...?', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41911), UNDEF(0x0), 'Hmph. Rather tenacious for a puppet.', UNDEF(0x0), INT(10), UNDEF(0x0), 'In that case...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.62699890136719), UNDEF(0x0), FLOAT(40.19200134277344), UNDEF(0x0), FLOAT(-80.49600219726562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.22699999809265137), UNDEF(0x0), FLOAT(71.22598266601562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.615999221801758), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.6199951171875), UNDEF(0x0), FLOAT(40.19200134277344), UNDEF(0x0), FLOAT(-80.67999267578125), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.22699999809265137), UNDEF(0x0), FLOAT(71.22598266601562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.615999221801758), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(62.875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-78.03097534179688), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(62.29998779296875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-76.99697875976562), UNDEF(0x0), FLOAT(238.25299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(63.85198974609375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-77.73098754882812), UNDEF(0x0), FLOAT(97.78799438476562), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvLand', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41103), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41111), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.48500061035156), UNDEF(0x0), FLOAT(41.339996337890625), UNDEF(0x0), FLOAT(-80.85397338867188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.97100067138672), UNDEF(0x0), FLOAT(-51.47599792480469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1409997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41912), UNDEF(0x0), "Don't disappoint me now!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(41913), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41109), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41245), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41581), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(68.06698608398438), UNDEF(0x0), FLOAT(40.407989501953125), UNDEF(0x0), FLOAT(-83.55499267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5089998245239258), UNDEF(0x0), FLOAT(-62.25599670410156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.951000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.782999038696289), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(70.25900268554688), UNDEF(0x0), FLOAT(40.105987548828125), UNDEF(0x0), FLOAT(-83.24798583984375), UNDEF(0x0), FLOAT(200.81097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.239990234375), UNDEF(0x0), FLOAT(41.11399841308594), UNDEF(0x0), FLOAT(-94.5780029296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.694000244140625), UNDEF(0x0), FLOAT(41.261993408203125), UNDEF(0x0), FLOAT(-83.03399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.670989990234375), UNDEF(0x0), FLOAT(41.813995361328125), UNDEF(0x0), FLOAT(-94.73797607421875), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(61.52198791503906), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.26998901367188), UNDEF(0x0), FLOAT(1.4549999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.73500061035156), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-88.25198364257812), UNDEF(0x0), FLOAT(312.5439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.64299011230469), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-88.11798095703125), UNDEF(0x0), FLOAT(63.868988037109375), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(124), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B[7]>', UNDEF(0x0), '<KR>Hah. The old lady picked a good time to send that', UNDEF(0x0), INT(10), UNDEF(0x0), 'backup.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "<K>'Preciate the save, Eisenschild. And same to you—", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.39799499511719), UNDEF(0x0), FLOAT(41.447998046875), UNDEF(0x0), FLOAT(-80.89297485351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.989997863769531), UNDEF(0x0), FLOAT(-28.949996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9549999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(11127), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'Save your thanks. I only came because I caught wind', UNDEF(0x0), INT(10), UNDEF(0x0), "of this little rat's nest.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "I didn't get my fill last night, so I was hoping you", UNDEF(0x0), INT(10), UNDEF(0x0), 'could sate my appetite.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(69.85800170898438), UNDEF(0x0), FLOAT(42.28099060058594), UNDEF(0x0), FLOAT(-83.781982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.352996826171875), UNDEF(0x0), FLOAT(57.51499938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.315999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDownEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41246), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.75999450683594), UNDEF(0x0), FLOAT(43.529998779296875), UNDEF(0x0), FLOAT(-99.3909912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.156997680664062), UNDEF(0x0), FLOAT(123.51199340820312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9219999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), 'Men, remain vigilant. The threat is still present!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(74.21600341796875), UNDEF(0x0), FLOAT(41.326995849609375), UNDEF(0x0), FLOAT(-84.96099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.25899994373321533), UNDEF(0x0), FLOAT(-16.093994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.839999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(74.49697875976562), UNDEF(0x0), FLOAT(41.32598876953125), UNDEF(0x0), FLOAT(-84.87997436523438), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(74.23098754882812), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.94497680664062), UNDEF(0x0), FLOAT(266.907958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(75.14297485351562), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-86.15899658203125), UNDEF(0x0), FLOAT(265.5079345703125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(58.01399230957031), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-78.823974609375), UNDEF(0x0), FLOAT(125.40298461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvLand', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvLand', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41111), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.282989501953125), UNDEF(0x0), FLOAT(41.39299011230469), UNDEF(0x0), FLOAT(-79.24298095703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.143997192382812), UNDEF(0x0), FLOAT(-165.8599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3979997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.12799072265625), UNDEF(0x0), FLOAT(41.391998291015625), UNDEF(0x0), FLOAT(-79.2039794921875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvLand', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41111), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.697998046875), UNDEF(0x0), FLOAT(41.28999328613281), UNDEF(0x0), FLOAT(-88.08798217773438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.39999771118164), UNDEF(0x0), FLOAT(-154.73297119140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Looks like we can't let up just yet!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.02699279785156), UNDEF(0x0), FLOAT(40.12699890136719), UNDEF(0x0), FLOAT(-78.0369873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.472000122070312), UNDEF(0x0), FLOAT(-4.795999526977539), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8519997596740723), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.02699279785156), UNDEF(0x0), FLOAT(41.11799621582031), UNDEF(0x0), FLOAT(-78.0369873046875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.472000122070312), UNDEF(0x0), FLOAT(-4.795999526977539), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0979995727539062), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01032', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01032', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01032', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'Violent Jaeger', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C2>Raaaah...!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'Violent Jaeger', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C2>A...D!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.42999267578125), UNDEF(0x0), FLOAT(41.037994384765625), UNDEF(0x0), FLOAT(-86.7919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.262996673583984), UNDEF(0x0), FLOAT(171.0849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.108999252319336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(61.80299377441406), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.90399169921875), UNDEF(0x0), FLOAT(70.04598999023438), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Hmph. Their strength has multiplied!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Are they some of the leftovers from last night's ritual?", UNDEF(0x0), INT(10), UNDEF(0x0), "...Let's do this!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.16899108886719), UNDEF(0x0), FLOAT(41.80799865722656), UNDEF(0x0), FLOAT(-94.11297607421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.185997009277344), UNDEF(0x0), FLOAT(-9.167999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.83599853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>We'll handle the foes that are closing in from behind!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>In that case, leave the enemies in front to us!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.39599609375), UNDEF(0x0), FLOAT(41.347991943359375), UNDEF(0x0), FLOAT(-80.9019775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.773998260498047), UNDEF(0x0), FLOAT(-65.3280029296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.245999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(62.875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-78.03097534179688), UNDEF(0x0), FLOAT(205.81597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(61.88398742675781), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-76.97097778320312), UNDEF(0x0), FLOAT(192.02496337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(64.16098022460938), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-77.63897705078125), UNDEF(0x0), FLOAT(223.4649658203125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "Now, let's have some fun, puppets!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QST221_10_00

    CallFunction("EVENT_BEGIN", [INT(7450)])
    CallFunction("camera_lookat", [FLOAT(63.91099548339844), FLOAT(41.183990478515625), FLOAT(-82.51300048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.5149993896484375), FLOAT(172.20196533203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.913999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'system/e_factor_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'system/e_factor_levelmax', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'system/e_factor_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle/cr0305_40_11', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/evgun001', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(124), '', '', INT(0)])
    CallFunction("chr_create", [INT(160), '', '', INT(0)])
    CallFunction("chr_create", [INT(11127), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0043', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0791', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0791', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0791', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0791_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0791_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0791_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0765', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0765', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0765', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0765', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(124), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(160), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11127), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.74198913574219), FLOAT(40.0), FLOAT(-89.20199584960938), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.83799743652344), FLOAT(40.0), FLOAT(-89.94699096679688), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(63.78599548339844), FLOAT(40.0), FLOAT(-80.448974609375), FLOAT(340.409912109375)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(61.35899353027344), FLOAT(40.0), FLOAT(-80.91497802734375), FLOAT(99.98199462890625)])
    CallFunction("chr_set_pos", [INT(124), FLOAT(63.709991455078125), FLOAT(42.0), FLOAT(-99.41998291015625), FLOAT(359.9959716796875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(62.70899963378906), FLOAT(42.0), FLOAT(-98.26699829101562), FLOAT(356.930908203125)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(64.47799682617188), FLOAT(42.0), FLOAT(-97.99298095703125), FLOAT(1.4529995918273926)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(61.02299499511719), FLOAT(42.0), FLOAT(-97.26998901367188), FLOAT(1.4549999237060547)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(65.70999145507812), FLOAT(42.0), FLOAT(-97.2509765625), FLOAT(1.4549999237060547)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(62.90998840332031), FLOAT(40.0), FLOAT(-79.25), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(62.334991455078125), FLOAT(40.0), FLOAT(-78.21600341796875), FLOAT(238.25299072265625)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(63.886993408203125), FLOAT(40.0), FLOAT(-78.94998168945312), FLOAT(97.78799438476562)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(66.13699340820312), FLOAT(40.0), FLOAT(-80.12698364257812), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(63.83000183105469), FLOAT(40.0), FLOAT(-81.91000366210938), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(67.6719970703125), FLOAT(40.0), FLOAT(-82.12100219726562), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(65.56298828125), FLOAT(40.0), FLOAT(-84.21298217773438), FLOAT(184.532958984375)])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvUdegumiFLoop'])
    Command("SetAnimation", [INT(40301), INT(3), 'AniAttachWeapon'])
    Command("SetAnimation", [INT(40302), INT(3), 'AniAttachWeapon'])
    Command("SetAnimation", [INT(40303), INT(3), 'AniAttachWeapon'])
    Command("SetAnimation", [INT(40304), INT(3), 'AniAttachWeapon'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvChr765BtlWait', INT(0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvChr765BtlWait', INT(0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvChr765BtlWait', INT(0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvChr765BtlWait', INT(0)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvMaekagamiLoop'])
    Command("SetAnimation", [INT(124), INT(2), 'AniEvUdegumiLoop'])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEv02005'])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEv02005'])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEv02005'])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(500), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(500), INT(40451), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(501), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(501), INT(40451), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(502), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(502), INT(40452), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(503), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(503), INT(40452), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(504), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(504), INT(40453), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(505), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(505), INT(40453), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(506), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(506), INT(40454), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(507), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(507), INT(40454), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(508), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(508), INT(40455), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(509), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(509), INT(40455), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(510), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(510), INT(40456), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(511), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(511), INT(40456), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(512), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(512), INT(40456), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(513), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(513), INT(40456), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightForeArm', or1(INT(3), INT(256))])
    CallFunction("CHR_ERASE", [INT(40454)])
    CallFunction("CHR_ERASE", [INT(40455)])
    CallFunction("CHR_ERASE", [INT(40456)])
    CallFunction("CHR_ERASE", [INT(160)])
    CallFunction("CHR_ERASE", [INT(124)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("CHR_ERASE", [INT(40303)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("chr_look_chr", [INT(11127), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(11127), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(11127), INT(0)])
    CallFunction("chr_set_flag", [INT(40501), or1(INT(4), INT(8))])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(63.8179931640625), FLOAT(41.183990478515625), FLOAT(-82.50799560546875), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.5149993896484375), FLOAT(172.20196533203125), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.913999557495117), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(5), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(0), FLOAT(63.74198913574219), FLOAT(40.0), FLOAT(-84.0579833984375), FLOAT(2.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(1), FLOAT(62.97698974609375), FLOAT(40.0), FLOAT(-84.47299194335938), FLOAT(2.0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_NO", [INT(11127), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11127), '<#E[3]#M_2#B_0>', 'Tch. Não estou chegando a lugar nenhum com esses vagabundos. Nesse', INT(10), 'ritmo, o rastro vai esfriar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[E]#M_2#B_0>', 'Gabriella!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("chr_wait_move", [INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [INT(0), INT(40451), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Ora, ora. Parece que você conseguiu uma bela captura.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11127), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(11127), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(11127)])
    CallFunction("camera_lookat", [FLOAT(63.60699462890625), FLOAT(40.959991455078125), FLOAT(-81.35198974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.305999755859375), FLOAT(24.183998107910156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.964999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.81599426269531), FLOAT(40.0), FLOAT(-83.08999633789062), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(63.20899963378906), FLOAT(40.0), FLOAT(-83.10897827148438), FLOAT(12.088996887207031)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(63.5419921875), FLOAT(40.0), FLOAT(-80.48199462890625), FLOAT(180.47198486328125)])
    CallFunction("CHR_HEAD_NO", [INT(11127), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11127), '<#E_8#M_2#B_0>', '<KR>Hã? O que vocês dois estão fazendo aqui? Ah. A', INT(10), 'chefe mandou vocês me checarem, não foi?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11127), INT(40451), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(62.72698974609375), FLOAT(40.4119873046875), FLOAT(-78.88897705078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.527000427246094), FLOAT(17.40099334716797), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4739999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.1619873046875), FLOAT(40.4119873046875), FLOAT(-78.98098754882812), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.527000427246094), FLOAT(17.40099334716797), FLOAT(-0.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4739999771118164), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11127), '<#E_0#M_0#B_0>', '<KR>Como você disse, reuni os últimos daqueles que', INT(10), 'nos atacaram.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11127), '<#E[1]#M_0#B_0>', '<KR>Imaginei que haveria alguns retardatários que tentariam', INT(10), 'se reagrupar em algum lugar.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.95399475097656), FLOAT(41.02799987792969), FLOAT(-81.4219970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.468997955322266), FLOAT(28.339996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4319992065429688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(11127), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11127), '<#E_8#M_0#B_0>', '<KR>Além disso, avistei um membro de uma tropa de jaegers ', INT(10), 'de elite que não participou do ataque, e eu...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(11127), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Espera, volta um pouco. O que é isso sobre jaegers de elite?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.55499267578125), FLOAT(41.3909912109375), FLOAT(-80.53399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.544998168945312), FLOAT(7.015998840332031), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9419999122619629), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(11127), '<#E_2#M_2#B[3]>', 'Eles são um tipo de perigo totalmente diferente comparados', INT(10), 'a esses bandidinhos de meia tigela.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11127), '<#E[3]#M_2#B_0>', 'Era apenas um único membro, e só tive um breve', INT(10), 'vislumbre dele...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11127), '<#E_6#M_2#B_0>', 'Mas se alguma ameaça traiçoeira ousar colocar', INT(10), 'a cabeça para fora, estarei lá para esmagá-la.', INT(10), 'Pelo bem do Yota.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.41899108886719), FLOAT(41.233001708984375), FLOAT(-81.23098754882812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.720998764038086), FLOAT(161.99200439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9829998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(63.092987060546875), FLOAT(40.0), FLOAT(-83.10897827148438), FLOAT(12.088996887207031)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(1), '<#E[G]#M_0#B_0>', '<K>Ahaha... Isso é tão a sua cara, Gabriella.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Imagino que a tal cobra traiçoeira tenha fugido, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(11127), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvTekosiRyoteEnd'])
    Command("Cmd_text_06", [INT(11127), '<#E[3]#M_0#B_0>', '<KR>É, ele fugiu com o rabo entre as pernas. Eu esperava', INT(10), 'arrancar algumas informações dele, mas—'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-9.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(11127), '#E_2#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(11127), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(64.5889892578125), FLOAT(42.51399230957031), FLOAT(-81.6409912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(59.197998046875), FLOAT(165.2049560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.522998809814453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(64.78598022460938), FLOAT(47.5889892578125), FLOAT(-78.593994140625), FLOAT(184.532958984375)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.99598693847656), FLOAT(40.0), FLOAT(-83.08999633789062), FLOAT(12.088996887207031)])
    CallFunction("CHR_SHOW", [INT(40501)])
    CallFunction("chr_look_chr", [INT(0), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(1), INT(40501), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11127), INT(40501), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvKintyo2'])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_6#B_0>', '<K>Acima de nós!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(64.18197631835938), FLOAT(40.55999755859375), FLOAT(-82.05099487304688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.875999450683594), FLOAT(15.484996795654297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.506999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.46099853515625), FLOAT(41.62098693847656), FLOAT(-82.2919921875), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.955997467041016), FLOAT(20.165000915527344), FLOAT(-5.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.021999359130859), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(64.74899291992188), FLOAT(40.0), FLOAT(-83.58999633789062), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(63.94200134277344), FLOAT(40.0), FLOAT(-83.5579833984375), FLOAT(12.088996887207031)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(60.50299072265625), FLOAT(40.0), FLOAT(-84.635986328125), FLOAT(180.47198486328125)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(64.13198852539062), FLOAT(43.688995361328125), FLOAT(-81.47897338867188), FLOAT(184.532958984375)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlBackStep'])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlBackStep'])
    CallFunction("chr_move_to", [INT(0), FLOAT(64.74899291992188), FLOAT(40.0), FLOAT(-86.29998779296875), multiply(FLOAT(4.0), FLOAT(1.5)), INT(0), INT(1024)])
    CallFunction("chr_move_to", [INT(1), FLOAT(63.94200134277344), FLOAT(40.0), FLOAT(-86.26898193359375), multiply(FLOAT(4.0), FLOAT(1.5)), INT(0), INT(1024)])
    CallFunction("chr_move_to", [INT(40501), FLOAT(64.13198852539062), FLOAT(40.0), FLOAT(-81.47897338867188), FLOAT(10.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(500), INT(40501), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("sound_play_se", [INT(41168), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(59.58099365234375), FLOAT(40.822998046875), FLOAT(-84.18197631835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.38299989700317383), FLOAT(-120.01300048828125), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.087997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(40501), INT(16)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.38800048828125), FLOAT(40.0), FLOAT(-88.25198364257812), FLOAT(345.5299072265625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.295989990234375), FLOAT(40.0), FLOAT(-88.11798095703125), FLOAT(12.088996887207031)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(59.58099365234375), FLOAT(40.0), FLOAT(-84.20797729492188), FLOAT(44.12300109863281)])
    Command("SetAnimation", [INT(11127), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEv30165', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(11127), INT(10), INT(1)])
    CallFunction("chr_turn_to", [INT(40501), FLOAT(239.89398193359375), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11127), '<#E_6#M[F]#B_0>', '<K>Merda!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(11127), FLOAT(0.2999999523162842)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', '<KR>Gabriella!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_SHOW", [INT(160)])
    CallFunction("CHR_SHOW", [INT(124)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40302)])
    CallFunction("CHR_SHOW", [INT(40303)])
    CallFunction("CHR_SHOW", [INT(40304)])
    CallFunction("sound_play_se", [INT(42043), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42044), FLOAT(-4.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.01199340820312), FLOAT(41.98899841308594), FLOAT(-81.75), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.79999542236328), FLOAT(30.712997436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6110000610351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlDamage'])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(-2), INT(40501), INT(0), INT(1), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42043), FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42044), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(160), '...?'])
    Command("Cmd_text_06", [INT(160), '<#E_0#M_0#B_0>', INT(11), INT(41911), 'Hmph. Bastante tenaz para uma marionete.', INT(10), 'Nesse caso...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(160), ''])
    CallFunction("camera_lookat", [FLOAT(62.62699890136719), FLOAT(40.19200134277344), FLOAT(-80.49600219726562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.22699999809265137), FLOAT(71.22598266601562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.615999221801758), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.6199951171875), FLOAT(40.19200134277344), FLOAT(-80.67999267578125), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.22699999809265137), FLOAT(71.22598266601562), FLOAT(-0.0), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.615999221801758), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_reset_flag", [INT(40501), INT(16)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(62.875), FLOAT(40.0), FLOAT(-78.03097534179688), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(62.29998779296875), FLOAT(40.0), FLOAT(-76.99697875976562), FLOAT(238.25299072265625)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(63.85198974609375), FLOAT(40.0), FLOAT(-77.73098754882812), FLOAT(97.78799438476562)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvLand', INT(0), INT(1)])
    CallFunction("sound_play_se", [INT(41103), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41111), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.48500061035156), FLOAT(41.339996337890625), FLOAT(-80.85397338867188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.97100067138672), FLOAT(-51.47599792480469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1409997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvArmed', FLOAT(0.5), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(160), INT(3), INT(0)])
    Command("Cmd_text_06", [INT(160), '<#E_0#M_4#B_0>', INT(11), INT(41912), 'Não me decepcione agora!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_voice", [INT(160), INT(41913), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_play_se", [INT(41109), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41245), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41581), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(68.06698608398438), FLOAT(40.407989501953125), FLOAT(-83.55499267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.5089998245239258), FLOAT(-62.25599670410156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.951000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.782999038696289), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(70.25900268554688), FLOAT(40.105987548828125), FLOAT(-83.24798583984375), FLOAT(200.81097412109375)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlKnockDown'])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.239990234375), FLOAT(41.11399841308594), FLOAT(-94.5780029296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(59.694000244140625), FLOAT(41.261993408203125), FLOAT(-83.03399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.670989990234375), FLOAT(41.813995361328125), FLOAT(-94.73797607421875), INT(8), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(61.52198791503906), FLOAT(42.0), FLOAT(-97.26998901367188), FLOAT(1.4549999237060547)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.73500061035156), FLOAT(40.0), FLOAT(-88.25198364257812), FLOAT(312.5439453125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.64299011230469), FLOAT(40.0), FLOAT(-88.11798095703125), FLOAT(63.868988037109375)])
    CallFunction("chr_look_chr", [INT(1), INT(124), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(124), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B[7]>', '<KR>Hah. A velha escolheu uma boa hora para enviar', INT(10), 'esse reforço.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11127), INT(124), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(11127), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11127), '<#E_2#M_A#B_0>', '<K>Valeu pelo salvamento, Eisenschild. E pra você—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11127), INT(160), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(61.39799499511719), FLOAT(41.447998046875), FLOAT(-80.89297485351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.989997863769531), FLOAT(-28.949996948242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9549999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(160), INT(11127), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(160), '<#E[1]#M_A#B_0>', 'Guarde seus agradecimentos. Só vim porque fiquei', INT(10), 'sabendo desse pequeno ninho de ratos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(160), INT(40501), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(160), '<#E_0#M_4#B_0>', 'Não me saciei na noite passada, então esperava', INT(10), 'que vocês pudessem satisfazer meu apetite.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(69.85800170898438), FLOAT(42.28099060058594), FLOAT(-83.781982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.352996826171875), FLOAT(57.51499938964844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.315999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlKnockDownEnd'])
    CallFunction("sound_play_se", [INT(41246), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(501), INT(40501), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(2), INT(1), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("effect_set_alpha", [INT(65535), INT(3002), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(63.75999450683594), FLOAT(43.529998779296875), FLOAT(-99.3909912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.156997680664062), FLOAT(123.51199340820312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9219999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(40454)])
    CallFunction("CHR_SHOW", [INT(40455)])
    CallFunction("CHR_SHOW", [INT(40456)])
    CallFunction("chr_look_chr", [INT(124), INT(40454), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(124), '<#E_6#M_6#B_0>', 'Homens, permaneçam vigilantes. A ameaça continua!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(74.21600341796875), FLOAT(41.326995849609375), FLOAT(-84.96099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.25899994373321533), FLOAT(-16.093994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.839999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(74.49697875976562), FLOAT(41.32598876953125), FLOAT(-84.87997436523438), INT(3), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(11127), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(40454), INT(3), 'AniEFactor'])
    Command("SetAnimation", [INT(40455), INT(3), 'AniEFactor'])
    Command("SetAnimation", [INT(40456), INT(3), 'AniEFactor'])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(74.23098754882812), FLOAT(40.0), FLOAT(-84.94497680664062), FLOAT(266.907958984375)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(75.14297485351562), FLOAT(40.0), FLOAT(-86.15899658203125), FLOAT(265.5079345703125)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(58.01399230957031), FLOAT(40.0), FLOAT(-78.823974609375), FLOAT(125.40298461914062)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(512), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(513), INT(0), FLOAT(0.0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40451), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40451), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40452), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40452), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40453), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40453), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40454), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40454), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40455), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40455), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightForeArm', or1(INT(3), INT(256))])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvLand', INT(0), INT(1)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvLand', INT(0), INT(1)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-16.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41111), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(58.282989501953125), FLOAT(41.39299011230469), FLOAT(-79.24298095703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.143997192382812), FLOAT(-165.8599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3979997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(58.12799072265625), FLOAT(41.391998291015625), FLOAT(-79.2039794921875), INT(3), INT(3), INT(-1)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEvLand', INT(0), INT(1)])
    CallFunction("sound_play_se", [INT(41111), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-16.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_look_chr", [INT(11127), INT(40456), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.697998046875), FLOAT(41.28999328613281), FLOAT(-88.08798217773438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.39999771118164), FLOAT(-154.73297119140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(1), INT(40451), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E_6#M_2#B_0>', 'Parece que ainda não podemos relaxar!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.02699279785156), FLOAT(40.12699890136719), FLOAT(-78.0369873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.472000122070312), FLOAT(-4.795999526977539), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8519997596740723), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.02699279785156), FLOAT(41.11799621582031), FLOAT(-78.0369873046875), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.472000122070312), FLOAT(-4.795999526977539), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0979995727539062), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(11127), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(124), INT(0), INT(0)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEv01032', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEv01032', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEv01032', INT(0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-16.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_animeclip_frame", [INT(40451), INT(30), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(40452), INT(32), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(40453), INT(35), INT(0)])
    Command("SetAnimation", [INT(40451), INT(3), 'AniEFactor'])
    Command("SetAnimation", [INT(40452), INT(3), 'AniEFactor'])
    Command("SetAnimation", [INT(40453), INT(3), 'AniEFactor'])
    CallFunction("chr_set_display_name", [INT(40451), 'Jaeger Violento'])
    Command("Cmd_text_06", [INT(40451), '<#E_0#M_0#B_0>', '<C2>Raaaah...!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40451), ''])
    CallFunction("chr_set_display_name", [INT(40452), 'Jaeger Violento'])
    Command("Cmd_text_06", [INT(40452), '<#E_0#M_0#B_0>', '<C2>A...D!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40452), ''])
    CallFunction("camera_lookat", [FLOAT(62.42999267578125), FLOAT(41.037994384765625), FLOAT(-86.7919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.262996673583984), FLOAT(171.0849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.108999252319336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(61.80299377441406), FLOAT(40.0), FLOAT(-84.90399169921875), FLOAT(70.04598999023438)])
    Command("Cmd_text_06", [INT(11127), '<#E_6#M_2#B_0>', 'Hmph. A força deles se multiplicou!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'São as sobras do ritual da noite passada?', INT(10), '...Vamos nessa!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.16899108886719), FLOAT(41.80799865722656), FLOAT(-94.11297607421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.185997009277344), FLOAT(-9.167999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.83599853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_YES", [INT(124), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(124), '<#E_2#M_2#B_0>', '<KR>Nós cuidamos dos inimigos vindo por trás!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(124), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '<K>Nesse caso, deixem os da frente com a gente!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(61.39599609375), FLOAT(41.347991943359375), FLOAT(-80.9019775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.773998260498047), FLOAT(-65.3280029296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.245999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(62.875), FLOAT(40.0), FLOAT(-78.03097534179688), FLOAT(205.81597900390625)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(61.88398742675781), FLOAT(40.0), FLOAT(-76.97097778320312), FLOAT(192.02496337890625)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(64.16098022460938), FLOAT(40.0), FLOAT(-77.63897705078125), FLOAT(223.4649658203125)])
    Command("Cmd_text_06", [INT(160), '<#E_2#M_A#B_0>', 'Agora, vamos nos divertir, marionetes!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3f8bc
    set_current_function("QST221_10_00_END")
    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Gaolang has joined the party as an active guest.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Gaolang will move and fight automatically.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_02C_03_SetGuest_GOURAN', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QST221_10_00', UNDEF(0x0), 'btl_QST221_10_00', UNDEF(0x0)],
    )

#Instructions QST221_10_00_END

    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Gaolang entrou para o grupo como convidado ativo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Gaolang se moverá e lutará automaticamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("party_join", [INT(160), INT(0), INT(1)])
    CallFunctionFromAnotherScript("system2", "ED9_3_02C_03_SetGuest_GOURAN", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_QST221_10_00', 'btl_QST221_10_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3f9e5
    set_current_function("QST221_11_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(7451), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.51199340820312), UNDEF(0x0), FLOAT(41.136993408203125), UNDEF(0x0), FLOAT(-84.12799072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.500999450683594), UNDEF(0x0), FLOAT(40.308990478515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.96099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'system/e_factor_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'system/e_factor_levelmax', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0043', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0791', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0791', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0791', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0791_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0791_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0791_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0765', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0765', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0765_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0765_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.735992431640625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.20199584960938), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.832000732421875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.94699096679688), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(64.72097778320312), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.0780029296875), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(65.91497802734375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-90.22299194335938), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(63.54499816894531), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-113.489990234375), UNDEF(0x0), FLOAT(359.9959716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(62.912994384765625), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-114.94598388671875), UNDEF(0x0), FLOAT(356.930908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(64.09799194335938), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-114.86599731445312), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(62.27198791503906), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-114.08499145507812), UNDEF(0x0), FLOAT(1.4549999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(64.81298828125), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-114.22598266601562), UNDEF(0x0), FLOAT(1.4549999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(69.19097900390625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-82.11697387695312), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(62.50898742675781), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-82.20797729492188), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(70.19497680664062), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-83.9229736328125), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(66.13699340820312), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-80.12698364257812), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(63.83000183105469), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-81.91000366210938), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(67.6719970703125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-82.12100219726562), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(65.56298828125), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-84.21298217773438), UNDEF(0x0), FLOAT(184.532958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(63.93299865722656), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-103.13998413085938), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(63.43499755859375), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.5780029296875), UNDEF(0x0), FLOAT(359.721923828125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'RightArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'LeftUpLeg', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), 'LeftArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.51199340820312), UNDEF(0x0), FLOAT(41.136993408203125), UNDEF(0x0), FLOAT(-84.12799072265625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.500999450683594), UNDEF(0x0), FLOAT(40.308990478515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.301998138427734), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36600), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), 'Root', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), 'Head', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), 'RightHand', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), 'LeftHand', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(14), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02525', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv03555', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02525', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv03555', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv03560', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv03560', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.11697387695312), UNDEF(0x0), FLOAT(40.735992431640625), UNDEF(0x0), FLOAT(-86.9739990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4629993438720703), UNDEF(0x0), FLOAT(154.57598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.388999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.14599609375), UNDEF(0x0), FLOAT(40.735992431640625), UNDEF(0x0), FLOAT(-87.44097900390625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4629993438720703), UNDEF(0x0), FLOAT(154.57598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.388999938964844), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.36199951171875), UNDEF(0x0), FLOAT(41.08099365234375), UNDEF(0x0), FLOAT(-89.23098754882812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.656997680664062), UNDEF(0x0), FLOAT(164.78900146484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.184000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.02297973632812), UNDEF(0x0), FLOAT(41.08099365234375), UNDEF(0x0), FLOAT(-89.33297729492188), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.656997680664062), UNDEF(0x0), FLOAT(164.78900146484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.184000015258789), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.983001708984375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.91497802734375), UNDEF(0x0), FLOAT(5.981998443603516), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(65.73397827148438), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.5789794921875), UNDEF(0x0), FLOAT(356.56689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(63.735992431640625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.20199584960938), UNDEF(0x0), FLOAT(2.6619997024536133), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(63.65998840332031), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.01300048828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(63.05999755859375), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.94497680664062), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(64.2449951171875), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.864990234375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(62.417999267578125), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.08499145507812), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(64.95999145507812), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.22598266601562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), '<KR>That settles that. In the end, they were nothing more', UNDEF(0x0), INT(10), UNDEF(0x0), 'than mere fakes.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>Even the jaegers have...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<KR>Completely lost consciousness this time, yeah.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>Now we have no one who can help track them.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "There's no need to fret. The Warriors of Kruga have", UNDEF(0x0), INT(10), UNDEF(0x0), 'joined the hunt and are pursuing them as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(124), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Looks like you've wrapped things up on your", UNDEF(0x0), INT(10), UNDEF(0x0), 'end, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.69898986816406), UNDEF(0x0), FLOAT(43.467987060546875), UNDEF(0x0), FLOAT(-96.5469970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.109996795654297), UNDEF(0x0), FLOAT(164.699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.441999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.6199951171875), UNDEF(0x0), FLOAT(43.467987060546875), UNDEF(0x0), FLOAT(-96.56900024414062), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.109996795654297), UNDEF(0x0), FLOAT(164.699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.441999912261963), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(63.64698791503906), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-96.5999755859375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Thinning out the herd proved difficult, considering', UNDEF(0x0), INT(10), UNDEF(0x0), 'their numbers.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'That machine was an archaism sold on the black', UNDEF(0x0), INT(10), UNDEF(0x0), 'market. It was likely a trap left behind by the', UNDEF(0x0), INT(10), UNDEF(0x0), 'aforementioned elite jaeger.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.87199401855469), UNDEF(0x0), FLOAT(42.48899841308594), UNDEF(0x0), FLOAT(-94.58599853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.15099334716797), UNDEF(0x0), FLOAT(19.929000854492188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9679994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(70.458984375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-80.43899536132812), UNDEF(0x0), FLOAT(195.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<KR>Yeah. Don't know if it was their handiwork for sure,", UNDEF(0x0), INT(10), UNDEF(0x0), "but this isn't the kind of thing your average thug", UNDEF(0x0), INT(10), UNDEF(0x0), 'would set up.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11127), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>This whole thing's become a real hassle. And now", UNDEF(0x0), INT(10), UNDEF(0x0), 'even the dragon is getting involved.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Let's take solace in having caught the fiend by its tail.", UNDEF(0x0), INT(10), UNDEF(0x0), "If we've done it once, we can do it again.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.220001220703125), UNDEF(0x0), FLOAT(41.30799865722656), UNDEF(0x0), FLOAT(-89.45199584960938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.910999298095703), UNDEF(0x0), FLOAT(-12.014999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7849998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.27398681640625), UNDEF(0x0), FLOAT(41.30799865722656), UNDEF(0x0), FLOAT(-89.43899536132812), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.910999298095703), UNDEF(0x0), FLOAT(-12.014999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7849998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.819000244140625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.68499755859375), UNDEF(0x0), FLOAT(150.5780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "(If I'm remembering right, weren't the Warriors of", UNDEF(0x0), INT(10), UNDEF(0x0), 'Kruga investigating the activities of another jaeger', UNDEF(0x0), INT(10), UNDEF(0x0), 'corps?)', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[8]#M_2#B_0>', UNDEF(0x0), '(Does that mean Eisenschild and them are...?)', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '(Working together? Yeah, probably.)', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B[7]>', UNDEF(0x0), "(And based on what Gabriella was sayin', it's one of", UNDEF(0x0), INT(10), UNDEF(0x0), "the elite corps they're after.)", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0>', UNDEF(0x0), "(She mentioned a 'dragon,' too. Didn't seem like she", UNDEF(0x0), INT(10), UNDEF(0x0), "was referring to Ixs there, so there's only one thing I", UNDEF(0x0), INT(10), UNDEF(0x0), 'can think of that fits the bill...)', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'Well, we can take this one step at a time.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[E]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.072998046875), UNDEF(0x0), FLOAT(42.80499267578125), UNDEF(0x0), FLOAT(-99.24697875976562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.903999328613281), UNDEF(0x0), FLOAT(-14.490997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.909999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.32499694824219), UNDEF(0x0), FLOAT(42.80499267578125), UNDEF(0x0), FLOAT(-99.17999267578125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.903999328613281), UNDEF(0x0), FLOAT(-14.490997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.909999847412109), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(63.50999450683594), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.76898193359375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(62.76100158691406), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-98.75698852539062), UNDEF(0x0), FLOAT(0.4950000047683716), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(64.98098754882812), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-98.32598876953125), UNDEF(0x0), FLOAT(0.49599993228912354), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(62.118988037109375), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.87698364257812), UNDEF(0x0), FLOAT(0.4919999837875366), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(65.69598388671875), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.66799926757812), UNDEF(0x0), FLOAT(0.49599993228912354), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.67799377441406), UNDEF(0x0), FLOAT(43.47099304199219), UNDEF(0x0), FLOAT(-103.32098388671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.637998580932617), UNDEF(0x0), FLOAT(-162.44598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.50600004196167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.4219970703125), UNDEF(0x0), FLOAT(43.47099304199219), UNDEF(0x0), FLOAT(-103.25299072265625), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.637998580932617), UNDEF(0x0), FLOAT(-162.44598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.50600004196167), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(63.167999267578125), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.39199829101562), UNDEF(0x0), FLOAT(7.566999435424805), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Hey, you guys. Nice job rounding up the remnants of', UNDEF(0x0), INT(10), UNDEF(0x0), 'that group from earlier.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'That accounts for nearly everyone who attacked the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Blacklight District, as well as the missing people who', UNDEF(0x0), INT(10), UNDEF(0x0), "turned up in Edith's outskirts.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "All that's left is the people who scurried off with", UNDEF(0x0), INT(10), UNDEF(0x0), 'those masked guys. Still, these are the last of the ones', UNDEF(0x0), INT(10), UNDEF(0x0), 'that were at large.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Once again, I owe you my thanks.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.99800109863281), UNDEF(0x0), FLOAT(41.64399719238281), UNDEF(0x0), FLOAT(-92.3079833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2609999179840088), UNDEF(0x0), FLOAT(-168.03497314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.943998336791992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.79998779296875), UNDEF(0x0), FLOAT(41.64399719238281), UNDEF(0x0), FLOAT(-92.26699829101562), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2609999179840088), UNDEF(0x0), FLOAT(-168.03497314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.943998336791992), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(63.51300048828125), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.38998413085938), UNDEF(0x0), FLOAT(7.566999435424805), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(64.27999877929688), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.13998413085938), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>Gin... Heh. So that's what's up.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>The assailants, and their masters in the memorial', UNDEF(0x0), INT(10), UNDEF(0x0), 'park... You were able to pinpoint the missing people', UNDEF(0x0), INT(10), UNDEF(0x0), 'from those groups.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>Heiyue must've played a hand in that.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.220001220703125), UNDEF(0x0), FLOAT(41.881988525390625), UNDEF(0x0), FLOAT(-93.73599243164062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.242996215820312), UNDEF(0x0), FLOAT(-8.96099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.943998336791992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.334991455078125), UNDEF(0x0), FLOAT(41.881988525390625), UNDEF(0x0), FLOAT(-93.71697998046875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.242996215820312), UNDEF(0x0), FLOAT(-8.96099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.943998336791992), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(11127), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Because many among them were of Eastern descent.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(124), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'It seems the high-ranking jaeger that was spotted got', UNDEF(0x0), INT(10), UNDEF(0x0), "away, but I'm told he's left the capital by now.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(160), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>Hmph. I was only following the terms of our', UNDEF(0x0), INT(10), UNDEF(0x0), 'agreement.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(11057), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>You don't owe me any thanks, kingpin. Now, then.", UNDEF(0x0), INT(10), UNDEF(0x0), "I'll be off.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Kids these days. So impatient. Well, do as you will.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.322998046875), UNDEF(0x0), FLOAT(41.25999450683594), UNDEF(0x0), FLOAT(-90.24298095703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.952999114990234), UNDEF(0x0), FLOAT(-5.18699836730957), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.133999824523926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.983001708984375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.61898803710938), UNDEF(0x0), FLOAT(150.5780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(64.64898681640625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-90.44400024414062), UNDEF(0x0), FLOAT(186.25299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(64.64898681640625), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-91.04299926757812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[E]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(160), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'So, this was one of your part-time jobs, was it? I was', UNDEF(0x0), INT(10), UNDEF(0x0), "curious to see how well you'd manage just the two", UNDEF(0x0), INT(10), UNDEF(0x0), 'of you.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(160), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "I'll admit, you fared better than I had expected.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(64.69400024414062), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-100.323974609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.11297607421875), UNDEF(0x0), FLOAT(41.39599609375), UNDEF(0x0), FLOAT(-91.81900024414062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5619997978210449), UNDEF(0x0), FLOAT(-176.79400634765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.116998672485352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.91400146484375), UNDEF(0x0), FLOAT(41.39599609375), UNDEF(0x0), FLOAT(-91.80697631835938), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5619997978210449), UNDEF(0x0), FLOAT(-176.79400634765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.116998672485352), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.87199401855469), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.60397338867188), UNDEF(0x0), FLOAT(177.114990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(63.12699890136719), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.38998413085938), UNDEF(0x0), FLOAT(7.566999435424805), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(63.89399719238281), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.13998413085938), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(65.5), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-99.00900268554688), UNDEF(0x0), FLOAT(192.281005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(66.16299438476562), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(-97.6309814453125), UNDEF(0x0), FLOAT(197.85797119140625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(64.74099731445312), UNDEF(0x0), FLOAT(42.09700012207031), UNDEF(0x0), FLOAT(-101.19699096679688), UNDEF(0x0), FLOAT(180.7879638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), FLOAT(64.74099731445312), UNDEF(0x0), FLOAT(42.09700012207031), UNDEF(0x0), FLOAT(-117.15399169921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<K>Umm... I guess we can take that as a compliment?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Maybe that was his idea of a parting gift.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.845001220703125), UNDEF(0x0), FLOAT(42.697998046875), UNDEF(0x0), FLOAT(-98.16098022460938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.836997985839844), UNDEF(0x0), FLOAT(-6.677000045776367), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(64.16000366210938), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-102.94497680664062), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(11057), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(11057), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>All right, you lot, no more dawdling. Get your asses', UNDEF(0x0), INT(10), UNDEF(0x0), 'in gear.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>We still have to tend to the wounded.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(64.16000366210938), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-91.01300048828125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(0.7659997940063477), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(40454), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.7509765625), UNDEF(0x0), FLOAT(41.37300109863281), UNDEF(0x0), FLOAT(-89.52099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.628997802734375), UNDEF(0x0), FLOAT(7.7779998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1489996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.77999877929688), UNDEF(0x0), FLOAT(41.37300109863281), UNDEF(0x0), FLOAT(-89.51199340820312), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.628997802734375), UNDEF(0x0), FLOAT(7.7779998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1489996910095215), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), FLOAT(65.78997802734375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-89.47299194335938), UNDEF(0x0), FLOAT(208.36895751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), INT(11057), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), INT(11127), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Gabriella, you go back to Yota. Probably will be past', UNDEF(0x0), INT(10), UNDEF(0x0), 'his bedtime when you return.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0), '#E[999998]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11127), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.980987548828125), UNDEF(0x0), FLOAT(41.49800109863281), UNDEF(0x0), FLOAT(-95.0269775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7719998359680176), UNDEF(0x0), FLOAT(-169.92999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.056999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(63.125), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-101.823974609375), UNDEF(0x0), FLOAT(357.137939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), FLOAT(63.99800109863281), UNDEF(0x0), FLOAT(40.55299377441406), UNDEF(0x0), FLOAT(-85.01998901367188), UNDEF(0x0), FLOAT(303.2769775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(67.44598388671875), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(-82.7349853515625), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(69.14898681640625), UNDEF(0x0), FLOAT(40.07798767089844), UNDEF(0x0), FLOAT(-86.677978515625), UNDEF(0x0), FLOAT(24.258995056152344), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(69.06500244140625), UNDEF(0x0), FLOAT(40.07798767089844), UNDEF(0x0), FLOAT(-82.93899536132812), UNDEF(0x0), FLOAT(28.617996215820312), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(63.54798889160156), UNDEF(0x0), FLOAT(40.07798767089844), UNDEF(0x0), FLOAT(-85.8499755859375), UNDEF(0x0), FLOAT(337.843994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(65.77099609375), UNDEF(0x0), FLOAT(40.07798767089844), UNDEF(0x0), FLOAT(-83.12197875976562), UNDEF(0x0), FLOAT(2.567999839782715), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(63.125), UNDEF(0x0), FLOAT(42.18998718261719), UNDEF(0x0), FLOAT(-103.39199829101562), UNDEF(0x0), FLOAT(352.39599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11057), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>You better skedaddle, too, spriggan. Before I report', UNDEF(0x0), INT(10), UNDEF(0x0), 'your ass for dragging a minor all over the place so late', UNDEF(0x0), INT(10), UNDEF(0x0), 'at night!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11057), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), '<K>What the hell, woman? YOU were the one who gave', UNDEF(0x0), INT(10), UNDEF(0x0), 'me this job in the first place!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[G]#M_0#B_0>', UNDEF(0x0), "<K>Less arguing, more following Gin's instructions.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Thus, the final missing persons were successfully', UNDEF(0x0), INT(10), UNDEF(0x0), 'rescued.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After making sure the surrounding area was safe, Van', UNDEF(0x0), INT(10), UNDEF(0x0), 'and Agnès returned to the Blacklight District.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QST221_11_00

    CallFunction("EVENT_BEGIN", [INT(7451)])
    CallFunction("party_is_join", [INT(160), INT(0)])
    JumpWhenFalse("Loc_158", LoadResult(0))
    CallFunction("party_separate", [INT(160), INT(0)])

    Label("Loc_158")

    CallFunction("camera_lookat", [FLOAT(65.51199340820312), FLOAT(41.136993408203125), FLOAT(-84.12799072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.500999450683594), FLOAT(40.308990478515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.96099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'system/e_factor_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'system/e_factor_levelmax', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(124), '', '', INT(0)])
    CallFunction("chr_create", [INT(160), '', '', INT(0)])
    CallFunction("chr_create", [INT(11133), '', '', INT(0)])
    CallFunction("chr_create", [INT(11057), '', '', INT(0)])
    CallFunction("chr_create", [INT(11127), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0043', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0791', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0791', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0791', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0791_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0791_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0791_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0765', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0765', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0765_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0765_c01', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(124), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(160), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11133), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11057), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11127), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.735992431640625), FLOAT(40.0), FLOAT(-89.20199584960938), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.832000732421875), FLOAT(40.0), FLOAT(-89.94699096679688), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(64.72097778320312), FLOAT(40.0), FLOAT(-89.0780029296875), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(65.91497802734375), FLOAT(40.0), FLOAT(-90.22299194335938), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(124), FLOAT(63.54499816894531), FLOAT(42.0), FLOAT(-113.489990234375), FLOAT(359.9959716796875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(62.912994384765625), FLOAT(42.0), FLOAT(-114.94598388671875), FLOAT(356.930908203125)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(64.09799194335938), FLOAT(42.0), FLOAT(-114.86599731445312), FLOAT(1.4529995918273926)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(62.27198791503906), FLOAT(42.0), FLOAT(-114.08499145507812), FLOAT(1.4549999237060547)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(64.81298828125), FLOAT(42.0), FLOAT(-114.22598266601562), FLOAT(1.4549999237060547)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(69.19097900390625), FLOAT(40.0), FLOAT(-82.11697387695312), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(62.50898742675781), FLOAT(40.0), FLOAT(-82.20797729492188), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(70.19497680664062), FLOAT(40.0), FLOAT(-83.9229736328125), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(66.13699340820312), FLOAT(40.0), FLOAT(-80.12698364257812), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(63.83000183105469), FLOAT(40.0), FLOAT(-81.91000366210938), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(67.6719970703125), FLOAT(40.0), FLOAT(-82.12100219726562), FLOAT(195.0159912109375)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(65.56298828125), FLOAT(40.0), FLOAT(-84.21298217773438), FLOAT(184.532958984375)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(63.93299865722656), FLOAT(42.0), FLOAT(-103.13998413085938), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(63.43499755859375), FLOAT(42.18998718261719), FLOAT(-103.5780029296875), FLOAT(359.721923828125)])
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvBtlWait'])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(500), INT(40501), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(2), INT(1), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(501), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(501), INT(40501), INT(0), INT(0), FLOAT(0.0), INT(0), INT(0), INT(180), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), '', or1(INT(3), INT(256))])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), FLOAT(1.0), FLOAT(1.0), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40451), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40451), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40452), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40452), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40453), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40453), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40454), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40454), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40455), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40455), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'RightArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'LeftUpLeg', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(-0.02499999850988388), INT(0), FLOAT(0.04999999701976776), INT(0), INT(0), INT(0), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), FLOAT(0.3999999761581421), 'LeftArm', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), or1(INT(128), INT(1024)), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40456), FLOAT(0.034999996423721313), INT(0), FLOAT(0.25), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), 'RightForeArm', or1(INT(3), INT(256))])
    Command("SetAnimation", [INT(40451), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(40452), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(40453), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(40454), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(40455), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(40456), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEvBtlWait'])
    CallFunction("CHR_ERASE", [INT(124)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("CHR_ERASE", [INT(40303)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(11133)])
    CallFunction("CHR_ERASE", [INT(11057)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_bridge_A', 'open', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(65.51199340820312), FLOAT(41.136993408203125), FLOAT(-84.12799072265625), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.500999450683594), FLOAT(40.308990478515625), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.301998138427734), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(5), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36600)])
    CallFunction("fade_in", [FLOAT(0.7999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(0.7999999523162842), FLOAT(0.25), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.0), FLOAT(2.0), FLOAT(2.0), 'Root', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.0), FLOAT(2.0), FLOAT(2.0), 'Head', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.0), FLOAT(2.0), FLOAT(2.0), 'RightHand', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.0), FLOAT(2.0), FLOAT(2.0), 'LeftHand', or1(INT(3), INT(256))])
    CallFunction("effect_play", [INT(65535), INT(14), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(2.0), FLOAT(2.0), FLOAT(2.0), 'Center_Point', or1(INT(3), INT(256))])
    CallFunction("wait_f", [INT(22)])
    CallFunction("chr_set_animeclip_speed", [INT(40501), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_set_color", [INT(40501), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(1.5), INT(0), INT(0)])
    CallFunction("wait_f", [INT(20)])
    CallFunction("chr_set_rim_power", [INT(40501), INT(1), FLOAT(1.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(40501), INT(3), INT(3), INT(3), FLOAT(1.5), INT(0), INT(0), INT(0)])
    CallFunction("wait_f", [INT(43)])
    CallFunction("chr_set_rim_power", [INT(40501), INT(0), FLOAT(0.19999998807907104), INT(2), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(19), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(4.0), FLOAT(4.0), FLOAT(4.0), '', or1(INT(3), INT(256))])
    CallFunction("wait_f", [INT(3)])
    CallFunction("chr_set_animeclip_speed", [INT(40501), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("chr_set_alpha", [INT(40501), FLOAT(0.0), FLOAT(0.25), INT(3)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniDetachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniDetachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniDetachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniDetachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniDetachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniDetachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEv02525'])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEv03555'])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEv02525'])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEv03555'])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEv03560'])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEv03560'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvDisarm'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.11697387695312), FLOAT(40.735992431640625), FLOAT(-86.9739990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.4629993438720703), FLOAT(154.57598876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.388999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.14599609375), FLOAT(40.735992431640625), FLOAT(-87.44097900390625), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.4629993438720703), FLOAT(154.57598876953125), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.388999938964844), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-4.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.36199951171875), FLOAT(41.08099365234375), FLOAT(-89.23098754882812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.656997680664062), FLOAT(164.78900146484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.184000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.02297973632812), FLOAT(41.08099365234375), FLOAT(-89.33297729492188), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.656997680664062), FLOAT(164.78900146484375), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.184000015258789), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.983001708984375), FLOAT(40.0), FLOAT(-89.91497802734375), FLOAT(5.981998443603516)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(65.73397827148438), FLOAT(40.0), FLOAT(-89.5789794921875), FLOAT(356.56689453125)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(63.735992431640625), FLOAT(40.0), FLOAT(-89.20199584960938), FLOAT(2.6619997024536133)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvWait'])
    CallFunction("CHR_SHOW", [INT(124)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40302)])
    CallFunction("CHR_SHOW", [INT(40303)])
    CallFunction("CHR_SHOW", [INT(40304)])
    CallFunction("chr_move_to", [INT(124), FLOAT(63.65998840332031), FLOAT(42.0), FLOAT(-97.01300048828125), multiply(FLOAT(2.0), INT(2)), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(63.05999755859375), FLOAT(42.0), FLOAT(-97.94497680664062), multiply(FLOAT(2.0), INT(2)), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(64.2449951171875), FLOAT(42.0), FLOAT(-97.864990234375), multiply(FLOAT(2.0), INT(2)), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(62.417999267578125), FLOAT(42.0), FLOAT(-97.08499145507812), multiply(FLOAT(2.0), INT(2)), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(64.95999145507812), FLOAT(42.0), FLOAT(-97.22598266601562), multiply(FLOAT(2.0), INT(2)), INT(2), INT(0)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(160), '<#E[1]#M_A#B_0>', '<KR>Isso resolve tudo. No final, eles não passavam', INT(10), 'de meras falsificações.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', '<K>Até mesmo os jaegers...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11127), INT(1), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(11127), '<#E[9]#M_2#B_0>', '<KR>Perderam completamente a consciência dessa vez, é.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(11127), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11127), '<#E_8#M_2#B_0>', '<KR>Agora não temos ninguém que possa ajudar a rastreá-los.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(124), 'Voz'])
    Command("Cmd_text_06", [INT(124), '<#E_0#M_0#B_0>', 'Não há necessidade de se preocupar. Os Guerreiros de Kruga', INT(10), 'entraram na caçada e também os estão perseguindo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(124), ''])
    CallFunction("chr_face", [INT(160), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(124), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(1), INT(124), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11127), INT(124), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(160), INT(124), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(0), INT(124), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(1), INT(124), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(11127), INT(124), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(160), INT(124), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(0)])
    CallFunction("chr_wait_turn", [INT(1)])
    CallFunction("chr_wait_turn", [INT(11127)])
    CallFunction("chr_wait_turn", [INT(160)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Parece que vocês terminaram as coisas por', INT(10), 'aí também.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.69898986816406), FLOAT(43.467987060546875), FLOAT(-96.5469970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.109996795654297), FLOAT(164.699951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.441999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.6199951171875), FLOAT(43.467987060546875), FLOAT(-96.56900024414062), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.109996795654297), FLOAT(164.699951171875), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.441999912261963), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(124), INT(0)])
    CallFunction("chr_set_pos", [INT(124), FLOAT(63.64698791503906), FLOAT(42.0), FLOAT(-96.5999755859375), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(124), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_HEAD_NO", [INT(124), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(124), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(124), '<#E[1]#M_0#B_0>', 'Diminuir o rebanho provou ser difícil, considerando', INT(10), 'os números deles.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(124), '<#E_0#M_0#B_0>', 'Aquela máquina era uma antiguidade vendida no mercado', INT(10), 'negro. Provavelmente uma armadilha deixada pelo', INT(10), 'jaeger de elite mencionado.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.87199401855469), FLOAT(42.48899841308594), FLOAT(-94.58599853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.15099334716797), FLOAT(19.929000854492188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.9679994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(70.458984375), FLOAT(40.0), FLOAT(-80.43899536132812), FLOAT(195.0159912109375)])
    Command("SetAnimation", [INT(11127), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(11127), '<#E[1]#M_2#B_0>', '<KR>É. Não sei se foi obra deles com certeza,', INT(10), 'mas isso não é o tipo de coisa que um bandido', INT(10), 'comum armaria.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11127), '<#E_2#M_2#B_0>', '<KR>Essa história toda virou um pé no saco. E agora', INT(10), 'até o dragão está se envolvendo.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(124), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(124), '<#E_0#M_0#B_0>', '<K>Vamos nos consolar por ter pego o demônio pelo rabo.', INT(10), 'Se conseguimos uma vez, podemos fazer de novo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(40301)])
    CallFunction("chr_wait_move", [INT(40302)])
    CallFunction("chr_wait_move", [INT(40303)])
    CallFunction("chr_wait_move", [INT(40304)])
    CallFunction("camera_lookat", [FLOAT(63.220001220703125), FLOAT(41.30799865722656), FLOAT(-89.45199584960938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.910999298095703), FLOAT(-12.014999389648438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7849998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.27398681640625), FLOAT(41.30799865722656), FLOAT(-89.43899536132812), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.910999298095703), FLOAT(-12.014999389648438), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7849998474121094), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.819000244140625), FLOAT(40.0), FLOAT(-89.68499755859375), FLOAT(150.5780029296875)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '(Se bem me lembro, os Guerreiros de Kruga não', INT(10), 'estavam investigando as atividades de outra', INT(10), 'corporação de jaegers?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[8]#M_2#B_0>', '(Isso significa que o Eisenschild e eles estão...?)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '(Trabalhando juntos? É, provavelmente.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B[7]>', '(E com base no que a Gabriella estava dizendo, é uma', INT(10), 'das corporações de elite que eles estão perseguindo.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0>', '(Ela mencionou um "dragão" também. Não parecia que ela', INT(10), 'estava se referindo ao Ixs, então só consigo pensar', INT(10), 'em uma coisa que se encaixa na descrição...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(11133), 'Voz'])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_A#B_0>', 'Bem, podemos dar um passo de cada vez.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(11133), ''])
    CallFunction("chr_look_chr", [INT(0), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(1), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(1), '#E[E]#M_2#B_0'])
    CallFunction("EMO_PA", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(11127), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(11127), '#E_0#M_0#B_0'])
    CallFunction("EMO_PA", [INT(11127), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(160), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(160), '#E_0#M_0#B_0'])
    CallFunction("EMO_PA", [INT(160), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(124), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(124), '#E_0#M_0#B_0'])
    CallFunction("EMO_PA", [INT(124), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(63.072998046875), FLOAT(42.80499267578125), FLOAT(-99.24697875976562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.903999328613281), FLOAT(-14.490997314453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.909999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.32499694824219), FLOAT(42.80499267578125), FLOAT(-99.17999267578125), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.903999328613281), FLOAT(-14.490997314453125), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.909999847412109), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(124), FLOAT(63.50999450683594), FLOAT(42.0), FLOAT(-97.76898193359375), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(62.76100158691406), FLOAT(42.0), FLOAT(-98.75698852539062), FLOAT(0.4950000047683716)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(64.98098754882812), FLOAT(42.0), FLOAT(-98.32598876953125), FLOAT(0.49599993228912354)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(62.118988037109375), FLOAT(42.0), FLOAT(-97.87698364257812), FLOAT(0.4919999837875366)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(65.69598388671875), FLOAT(42.0), FLOAT(-97.66799926757812), FLOAT(0.49599993228912354)])
    CallFunction("CHR_SHOW", [INT(11133)])
    CallFunction("CHR_SHOW", [INT(11057)])
    CallFunction("chr_turn_to_chr", [INT(124), INT(11133), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(40301), INT(11133), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40302), INT(11133), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(40303), INT(11133), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40304), INT(11133), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.67799377441406), FLOAT(43.47099304199219), FLOAT(-103.32098388671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.637998580932617), FLOAT(-162.44598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.50600004196167), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.4219970703125), FLOAT(43.47099304199219), FLOAT(-103.25299072265625), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.637998580932617), FLOAT(-162.44598388671875), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.50600004196167), INT(8), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(8), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(63.167999267578125), FLOAT(42.18998718261719), FLOAT(-103.39199829101562), FLOAT(7.566999435424805)])
    CallFunction("chr_wait_turn", [INT(124)])
    CallFunction("chr_wait_turn", [INT(40301)])
    CallFunction("chr_wait_turn", [INT(40302)])
    CallFunction("chr_wait_turn", [INT(40303)])
    CallFunction("chr_wait_turn", [INT(40304)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvYareyare'])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B_0>', 'Ei, pessoal. Bom trabalho reunindo os remanescentes', INT(10), 'daquele grupo de antes.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(11057), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(11057), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(11057), '<#E[1]#M_0#B_0>', 'Isso cobre quase todos que atacaram o Distrito', INT(10), 'Blacklight, assim como as pessoas desaparecidas que', INT(10), 'surgiram nos arredores de Edith.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11057), '<#E_0#M_0#B_0>', 'Só restam as pessoas que fugiram com aqueles', INT(10), 'mascarados. Ainda assim, esses são os últimos que', INT(10), 'estavam à solta.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11057), '<#E_0#M_0#B_0>', 'Mais uma vez, eu lhes devo meus agradecimentos.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.99800109863281), FLOAT(41.64399719238281), FLOAT(-92.3079833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.2609999179840088), FLOAT(-168.03497314453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.943998336791992), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.79998779296875), FLOAT(41.64399719238281), FLOAT(-92.26699829101562), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.2609999179840088), FLOAT(-168.03497314453125), FLOAT(-0.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.943998336791992), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(10), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(63.51300048828125), FLOAT(42.18998718261719), FLOAT(-103.38998413085938), FLOAT(7.566999435424805)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(64.27999877929688), FLOAT(42.18998718261719), FLOAT(-103.13998413085938), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>Gin... Heh. Então é isso.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(1), '<#E[1]#M_0#B_0>', '<K>Os agressores e seus mestres no parque memorial...', INT(10), 'Você conseguiu identificar as pessoas desaparecidas', INT(10), 'desses grupos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(160), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_0#B_0>', '<K>A Heiyue deve ter ajudado nisso.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(63.220001220703125), FLOAT(41.881988525390625), FLOAT(-93.73599243164062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.242996215820312), FLOAT(-8.96099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.943998336791992), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.334991455078125), FLOAT(41.881988525390625), FLOAT(-93.71697998046875), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.242996215820312), FLOAT(-8.96099853515625), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.943998336791992), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(124), INT(11127), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(124), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(124), '<#E[1]#M_0#B_0>', 'Porque muitos entre eles eram de descendência oriental.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(124), '<#E_0#M_0#B_0>', 'Parece que o jaeger de alta patente que foi avistado', INT(10), 'escapou, mas me disseram que ele já deixou a capital.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(160), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(160), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(160), '<#E[1]#M_0#B_0>', '<K>Hmph. Eu estava apenas seguindo os termos do nosso', INT(10), 'acordo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(160), INT(11057), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(160), '<#E_0#M_0#B_0>', '<K>Você não me deve agradecimentos, chefona. Agora,', INT(10), 'então. Eu vou nessa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11057), INT(160), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11057), '<#E_8#M_0#B_0>', '<KR>Crianças hoje em dia. Tão impacientes. Bem,', INT(10), 'faça como quiser.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(64.322998046875), FLOAT(41.25999450683594), FLOAT(-90.24298095703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.952999114990234), FLOAT(-5.18699836730957), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.133999824523926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(160), INT(16)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.983001708984375), FLOAT(40.0), FLOAT(-89.61898803710938), FLOAT(150.5780029296875)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(64.64898681640625), FLOAT(40.0), FLOAT(-90.44400024414062), FLOAT(186.25299072265625)])
    CallFunction("chr_move_to", [INT(160), FLOAT(64.64898681640625), FLOAT(40.0), FLOAT(-91.04299926757812), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(160)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(160), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(160), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(1), '#E[E]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(160), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(160), '<#E[1]#M_0#B_0>', 'Então, esse era um dos seus bicos, era? Eu estava', INT(10), 'curioso pra ver como vocês se sairiam,', INT(10), 'só os dois.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(160), '<#E_0#M_A#B_0>', 'Admito, vocês se saíram melhor do que eu esperava.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(160), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(160), FLOAT(64.69400024414062), FLOAT(42.0), FLOAT(-100.323974609375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(64.11297607421875), FLOAT(41.39599609375), FLOAT(-91.81900024414062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.5619997978210449), FLOAT(-176.79400634765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.116998672485352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.91400146484375), FLOAT(41.39599609375), FLOAT(-91.80697631835938), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.5619997978210449), FLOAT(-176.79400634765625), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.116998672485352), INT(8), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(8), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(160), INT(0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(62.87199401855469), FLOAT(40.0), FLOAT(-89.60397338867188), FLOAT(177.114990234375)])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(63.12699890136719), FLOAT(42.18998718261719), FLOAT(-103.38998413085938), FLOAT(7.566999435424805)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(63.89399719238281), FLOAT(42.18998718261719), FLOAT(-103.13998413085938), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(65.5), FLOAT(42.0), FLOAT(-99.00900268554688), FLOAT(192.281005859375)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(66.16299438476562), FLOAT(42.0), FLOAT(-97.6309814453125), FLOAT(197.85797119140625)])
    CallFunction("chr_set_pos", [INT(160), FLOAT(64.74099731445312), FLOAT(42.09700012207031), FLOAT(-101.19699096679688), FLOAT(180.7879638671875)])
    CallFunction("chr_move_to", [INT(160), FLOAT(64.74099731445312), FLOAT(42.09700012207031), FLOAT(-117.15399169921875), FLOAT(1.0), INT(1), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_0#B_0>', '<K>Hmm... Acho que podemos considerar isso um elogio?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Talvez tenha sido a ideia dele de um presente de despedida.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(62.845001220703125), FLOAT(42.697998046875), FLOAT(-98.16098022460938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.836997985839844), FLOAT(-6.677000045776367), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(160)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(64.16000366210938), FLOAT(42.18998718261719), FLOAT(-102.94497680664062), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11133), INT(11057), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(124), INT(11057), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11057), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11057), INT(2), 'AniEvTeburiRyote'])
    Command("Cmd_text_06", [INT(11057), '<#E_0#M_0#B_0>', '<KR>Muito bem, pessoal, sem enrolação. Mexam esses', INT(10), 'traseiros.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11057), INT(40451), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11057), '<#E_0#M_0#B_0>', '<KR>Ainda temos que cuidar dos feridos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(124), FLOAT(0.2999999523162842)])
    CallFunction("chr_move_to", [INT(11133), FLOAT(64.16000366210938), FLOAT(40.0), FLOAT(-91.01300048828125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_turn_to", [INT(124), FLOAT(0.7659997940063477), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(40301), INT(40454), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40302), INT(40454), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40303), INT(40454), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40304), INT(40454), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(124)])
    CallFunction("camera_lookat", [FLOAT(65.7509765625), FLOAT(41.37300109863281), FLOAT(-89.52099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.628997802734375), FLOAT(7.7779998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1489996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.77999877929688), FLOAT(41.37300109863281), FLOAT(-89.51199340820312), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.628997802734375), FLOAT(7.7779998779296875), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1489996910095215), INT(8), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(8), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(11127), FLOAT(65.78997802734375), FLOAT(40.0), FLOAT(-89.47299194335938), FLOAT(208.36895751953125)])
    CallFunction("chr_look_chr", [INT(11127), INT(11057), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11057), INT(11127), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11057), '<#E_0#M_0#B_0>', '<KR>Gabriella, volte para o Yota. Provavelmente já vai ter', INT(10), 'passado da hora de dormir dele quando você voltar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(11127), '#E[999998]#M_4#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(11127), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(62.980987548828125), FLOAT(41.49800109863281), FLOAT(-95.0269775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.7719998359680176), FLOAT(-169.92999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.056999206542969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_turn", [INT(40301)])
    CallFunction("chr_stop_turn", [INT(40302)])
    CallFunction("chr_stop_turn", [INT(40303)])
    CallFunction("chr_stop_turn", [INT(40304)])
    CallFunction("chr_stop_move", [INT(11133), INT(0)])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(63.125), FLOAT(42.18998718261719), FLOAT(-101.823974609375), FLOAT(357.137939453125)])
    CallFunction("chr_set_pos", [INT(124), FLOAT(63.99800109863281), FLOAT(40.55299377441406), FLOAT(-85.01998901367188), FLOAT(303.2769775390625)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(67.44598388671875), FLOAT(40.0), FLOAT(-82.7349853515625), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(124), INT(2), 'AniEvSquatLoop'])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSquatLoop'])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(69.14898681640625), FLOAT(40.07798767089844), FLOAT(-86.677978515625), FLOAT(24.258995056152344)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(69.06500244140625), FLOAT(40.07798767089844), FLOAT(-82.93899536132812), FLOAT(28.617996215820312)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(63.54798889160156), FLOAT(40.07798767089844), FLOAT(-85.8499755859375), FLOAT(337.843994140625)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(65.77099609375), FLOAT(40.07798767089844), FLOAT(-83.12197875976562), FLOAT(2.567999839782715)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvSquatLoop'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvSquatLoop'])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(63.125), FLOAT(42.18998718261719), FLOAT(-103.39199829101562), FLOAT(352.39599609375)])
    CallFunction("chr_look_chr", [INT(11057), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("CHR_HEAD_NO", [INT(11057), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(11057), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(11057), '<#E_2#M_2#B_0>', '<KR>É melhor você dar o fora também, spriggan. Antes que', INT(10), 'eu te denuncie por arrastar uma menor por aí tão', INT(10), 'tarde da noite!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(0), INT(11057), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburiRyote'])
    Command("Cmd_text_06", [INT(0), '<#E_A#M_2#B_0>', '<K>Mas que inferno, mulher? FOI VOCÊ quem me deu', INT(10), 'esse trabalho pra começo de conversa!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(1), '<#E[G]#M_0#B_0>', '<K>Menos discussão, mais obediência às instruções da Gin.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Assim, as últimas pessoas desaparecidas foram', INT(10), 'resgatadas com sucesso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Após garantir que a área ao redor estava segura, Van', INT(10), 'e Agnès retornaram ao Distrito Blacklight.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44b52
    set_current_function("QST221_11_00_END")
    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(160), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QST221_11_00_END

    CallFunction("party_is_join", [INT(160), INT(0)])
    JumpWhenFalse("Loc_159", LoadResult(0))
    CallFunction("party_separate", [INT(160), INT(0)])

    Label("Loc_159")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44be0
    set_current_function("ST_Out_Culvert")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(9008), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

#Instructions ST_Out_Culvert

    CallFunction("ST_PLAY", [INT(9008), FLOAT(180.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44c0a
    set_current_function("MP_SPOT_078")
    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(3579), UNDEF(0x0)],
    )

#Instructions MP_SPOT_078

    CallFunction("set_flag", [INT(3579)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44c28
    set_current_function("AV_01_0022")
    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = ['AV_01_0022', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(335), UNDEF(0x0)],
    )

#Instructions AV_01_0022

    CallFunction("map_event_box_set_enable", ['AV_01_0022', INT(0)])
    CallFunction("avoice_play", [INT(335), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44c67
    set_current_function("AV_01_0024")
    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = ['AV_01_0024', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(337), UNDEF(0x0)],
    )

#Instructions AV_01_0024

    CallFunction("map_event_box_set_enable", ['AV_01_0024', INT(0)])
    CallFunction("avoice_play", [INT(337), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44ca6
    set_current_function("EV_MapJump")
    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_MapJump

    CallFunction("STOPPER_BEGIN", [])
    CallFunction("map_entry_jump", [LoadVar("PARAM_0")])
    CallFunction("mapjump_open", [INT(1), INT(1)])
    CallFunction("STOPPER_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x44cfe
    set_current_function("LP_Switch_1")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_A', UNDEF(0x0), 'on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41450), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(73.37197875976562), UNDEF(0x0), FLOAT(62.42498779296875), UNDEF(0x0), FLOAT(-123.302978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(48.83099365234375), UNDEF(0x0), FLOAT(-60.256988525390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(73.75), UNDEF(0x0), FLOAT(62.42498779296875), UNDEF(0x0), FLOAT(-122.77099609375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(48.826995849609375), UNDEF(0x0), FLOAT(-48.93598937988281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.031000137329102), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.8699951171875), UNDEF(0x0), FLOAT(44.25099182128906), UNDEF(0x0), FLOAT(-97.625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.229999542236328), UNDEF(0x0), FLOAT(-161.89300537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4389996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.83697509765625), UNDEF(0x0), FLOAT(44.2139892578125), UNDEF(0x0), FLOAT(-97.61398315429688), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.666000366210938), UNDEF(0x0), FLOAT(-160.51800537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4439997673034668), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_A', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40255), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(2600), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_bridge_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch_1

    CallFunction("GM_BEGIN", [])
    CallFunction("map_obj_play_animeclip", ['d66_swt_A', 'on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41450), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(73.37197875976562), FLOAT(62.42498779296875), FLOAT(-123.302978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(48.83099365234375), FLOAT(-60.256988525390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.029998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(73.75), FLOAT(62.42498779296875), FLOAT(-122.77099609375), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(48.826995849609375), FLOAT(-48.93598937988281), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.031000137329102), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(40254), FLOAT(-9.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_bridge_A', 'open', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_se_volume", [INT(40254), FLOAT(-4.0), FLOAT(0.2999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(66.8699951171875), FLOAT(44.25099182128906), FLOAT(-97.625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.229999542236328), FLOAT(-161.89300537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4389996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(66.83697509765625), FLOAT(44.2139892578125), FLOAT(-97.61398315429688), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.666000366210938), FLOAT(-160.51800537109375), FLOAT(-0.0), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4439997673034668), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("map_obj_wait_animeclip", ['d66_gim_bridge_A', INT(0)])
    CallFunction("sound_play_se", [INT(40255), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40254), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("set_flag", [INT(2600)])
    CallFunction("map_obj_set_flag", ['d66_gim_bridge_c1', INT(512)])
    CallFunction("map_obj_set_flag", ['d66_gim_bridge_c2', INT(512)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_1', INT(0)])
    CallFunction("GM_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x45247
    set_current_function("LP_Switch_2")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_B', UNDEF(0x0), 'on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41450), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.654998779296875), UNDEF(0x0), FLOAT(47.79499816894531), UNDEF(0x0), FLOAT(-240.47296142578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.446998596191406), UNDEF(0x0), FLOAT(-162.00994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.763999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.7659912109375), UNDEF(0x0), FLOAT(49.12998962402344), UNDEF(0x0), FLOAT(-240.79498291015625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.319000244140625), UNDEF(0x0), FLOAT(-165.656005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.14099884033203), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.760986328125), UNDEF(0x0), FLOAT(53.09999084472656), UNDEF(0x0), FLOAT(-242.906982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.708000183105469), UNDEF(0x0), FLOAT(-153.09197998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.333000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40920), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_B', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch_2

    CallFunction("GM_BEGIN", [])
    CallFunction("map_obj_play_animeclip", ['d66_swt_B', 'on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41450), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(63.654998779296875), FLOAT(47.79499816894531), FLOAT(-240.47296142578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.446998596191406), FLOAT(-162.00994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.763999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.7659912109375), FLOAT(49.12998962402344), FLOAT(-240.79498291015625), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.319000244140625), FLOAT(-165.656005859375), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(19.14099884033203), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(4)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(64.760986328125), FLOAT(53.09999084472656), FLOAT(-242.906982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.708000183105469), FLOAT(-153.09197998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.333000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40920), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_set_flag", ['d66_gim_light_off_B', INT(1024)])
    CallFunction("map_obj_reset_flag", ['d66_gim_light_on_B', INT(1024)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("set_flag", [INT(2601)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_2', INT(0)])
    CallFunction("flag", [INT(2601)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(2602)])
    JumpWhenFalse("Loc_160", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("OpenDoor00", [])

    Label("Loc_160")

    CallFunction("GM_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4565c
    set_current_function("LP_Switch_3")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_swt_C', UNDEF(0x0), 'on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(41450), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.654998779296875), UNDEF(0x0), FLOAT(47.79499816894531), UNDEF(0x0), FLOAT(-240.47296142578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.446998596191406), UNDEF(0x0), FLOAT(-162.00994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.763999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.7659912109375), UNDEF(0x0), FLOAT(49.12998962402344), UNDEF(0x0), FLOAT(-240.79498291015625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.319000244140625), UNDEF(0x0), FLOAT(-165.656005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.14099884033203), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.760986328125), UNDEF(0x0), FLOAT(53.09999084472656), UNDEF(0x0), FLOAT(-242.906982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.708000183105469), UNDEF(0x0), FLOAT(-153.09197998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.333000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40920), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_off_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_light_on_C', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2601), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(2602), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), INT(16777216), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch_3

    CallFunction("GM_BEGIN", [])
    CallFunction("map_obj_play_animeclip", ['d66_swt_C', 'on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41450), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(63.654998779296875), FLOAT(47.79499816894531), FLOAT(-240.47296142578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.446998596191406), FLOAT(-162.00994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.763999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.7659912109375), FLOAT(49.12998962402344), FLOAT(-240.79498291015625), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.319000244140625), FLOAT(-165.656005859375), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(19.14099884033203), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(4)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(64.760986328125), FLOAT(53.09999084472656), FLOAT(-242.906982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.708000183105469), FLOAT(-153.09197998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.333000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40920), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_set_flag", ['d66_gim_light_off_C', INT(1024)])
    CallFunction("map_obj_reset_flag", ['d66_gim_light_on_C', INT(1024)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("set_flag", [INT(2602)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch_3', INT(0)])
    CallFunction("flag", [INT(2601)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(2602)])
    JumpWhenFalse("Loc_161", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("OpenDoor00", [])
    CallFunction("map_obj_reset_flag", ['d66_gim_dor00', INT(16777216)])

    Label("Loc_161")

    CallFunction("GM_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x45a8c
    set_current_function("OpenDoor00")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.75799560546875), UNDEF(0x0), FLOAT(44.667999267578125), UNDEF(0x0), FLOAT(-229.97296142578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.349998474121094), UNDEF(0x0), FLOAT(171.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.967998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.615997314453125), UNDEF(0x0), FLOAT(44.5), UNDEF(0x0), FLOAT(-229.99298095703125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.181999206542969), UNDEF(0x0), FLOAT(172.44097900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.924999237060547), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'reiease1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40255), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'open1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40255), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.75799560546875), UNDEF(0x0), FLOAT(44.667999267578125), UNDEF(0x0), FLOAT(-229.97296142578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.349998474121094), UNDEF(0x0), FLOAT(171.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.967998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.615997314453125), UNDEF(0x0), FLOAT(44.5), UNDEF(0x0), FLOAT(-229.99298095703125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.181999206542969), UNDEF(0x0), FLOAT(172.44097900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.924999237060547), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'reiease1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40255), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['d66_gim_dor00', UNDEF(0x0), 'open1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(40255), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions OpenDoor00

    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(62.75799560546875), FLOAT(44.667999267578125), FLOAT(-229.97296142578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.349998474121094), FLOAT(171.37298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.967998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(62.615997314453125), FLOAT(44.5), FLOAT(-229.99298095703125), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.181999206542969), FLOAT(172.44097900390625), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.924999237060547), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_dor00', 'reiease1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40255), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40254), FLOAT(-5.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['d66_gim_dor00', 'open1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_play_se", [INT(40255), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40254), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()