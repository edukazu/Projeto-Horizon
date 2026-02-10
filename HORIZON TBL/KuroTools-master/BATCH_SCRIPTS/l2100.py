from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l2100",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_DISABLE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "CHR_RESET_BIKE_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "CHR_SET_BIKE_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEvRideBikeWait', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "CN_20_00_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_20_00_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_20_00_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_20_00_03_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "EFFECT_PLAY_POS",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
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
	name= "EMO_PA_NO_SE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_TEN",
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
	name= "EV_04_13_15",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_AF_BLADE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_AF_FIRE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_AF_MOVE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_ENEMY_LANDING",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_FAR_BTL",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_GUNSHIP_MISSILE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_TANK_FIRE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_15_TANK_MOVE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "Insa_01b",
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
	name= "MoveCar_L2100",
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
	name= "QSR201_05_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR201_05_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR201_05_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR201_05_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR201_05_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR201_05_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR201_05_02_RIFLE_STAND_UP",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_03_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_03_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR212_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QuestAddSP",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "StartMapLoop",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "StopMapLoop",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "chr_adjust_motion_speed_by_move_to_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_change_skin",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "chr_curve_add",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_reset",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_detach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_has_ani_function",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_roll",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_set_animeclip_blend_easing",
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
	name= "chr_set_dynamic_bone_move_sensitivity",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_wind_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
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
	name= "chr_wait_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "effect_set_transform",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "global_work",
	input_args  = [UNDEF(0x1)],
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
	name= "map_reset_loop_move",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_start_loop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "menu_additem",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_close",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_create",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(32)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_open",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(1), ''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "rand",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "set_global_work",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x211cc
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
#original file addr: 0x211de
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
#original file addr: 0x211f4
    set_current_function("terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions terminate

    Command("Cmd_system_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2120f
    set_current_function("wait_terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_terminate

    Command("Cmd_system_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2122a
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
#original file addr: 0x21240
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
#original file addr: 0x2126a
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
#original file addr: 0x21285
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
#original file addr: 0x212a0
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
#original file addr: 0x212c5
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
#original file addr: 0x212e5
    set_current_function("chr_look_roll")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_roll

    Command("Cmd_characters_07", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21305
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
#original file addr: 0x21320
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
#original file addr: 0x21354
    set_current_function("chr_move_forward")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_forward

    Command("Cmd_characters_0A", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2137e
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
#original file addr: 0x21394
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
#original file addr: 0x213af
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
#original file addr: 0x213cf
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
#original file addr: 0x213f9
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
#original file addr: 0x21423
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
#original file addr: 0x21439
    set_current_function("chr_curve_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_reset

    Command("Cmd_characters_11", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2144f
    set_current_function("chr_curve_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_add

    Command("Cmd_characters_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21474
    set_current_function("chr_curve_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_to

    Command("Cmd_characters_13", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21499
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
#original file addr: 0x214cd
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
#original file addr: 0x214f7
    set_current_function("chr_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip

    Command("Cmd_characters_19", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21512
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
#original file addr: 0x21532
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
#original file addr: 0x21552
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
#original file addr: 0x21581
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
#original file addr: 0x215b0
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
#original file addr: 0x215df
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
#original file addr: 0x21604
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
#original file addr: 0x21629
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
#original file addr: 0x21644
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
#original file addr: 0x2165a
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
#original file addr: 0x2167f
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
#original file addr: 0x216a4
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
#original file addr: 0x216ba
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
#original file addr: 0x216c7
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
#original file addr: 0x216e7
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
#original file addr: 0x21720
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
#original file addr: 0x2173b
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
#original file addr: 0x2175b
    set_current_function("global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions global_work

    Command("Cmd_system_0C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2176d
    set_current_function("set_global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_global_work

    Command("Cmd_system_0D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21788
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
#original file addr: 0x2179e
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
#original file addr: 0x217ab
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
#original file addr: 0x217c2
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
#original file addr: 0x217d8
    set_current_function("map_start_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_start_loop_move

    Command("Cmd_map_1C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x217f3
    set_current_function("map_reset_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

#Instructions map_reset_loop_move

    Command("Cmd_map_1F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21800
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
#original file addr: 0x2181b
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
#original file addr: 0x21840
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
#original file addr: 0x21860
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
#original file addr: 0x21880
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
#original file addr: 0x21896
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
#original file addr: 0x218b1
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
#original file addr: 0x218d1
    set_current_function("chr_set_dynamic_bone_move_sensitivity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(98), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_move_sensitivity

    Command("Cmd_characters_62", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x218ec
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
#original file addr: 0x21907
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
#original file addr: 0x2193b
    set_current_function("EMO_PA")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2197a
    set_current_function("EMO_PA_NO_SE")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions EMO_PA_NO_SE

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x219b9
    set_current_function("EMO_TEN")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x219f8
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a37
    set_current_function("chr_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_chr

    Command("Cmd_characters_8C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a66
    set_current_function("chr_detach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(141), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_detach_chr

    Command("Cmd_characters_8D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a81
    set_current_function("chr_has_ani_function")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(150), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_has_ani_function

    Command("Cmd_characters_96", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a98
    set_current_function("chr_change_skin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(158), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_change_skin

    Command("Cmd_characters_9E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ab8
    set_current_function("chr_set_wind_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(162), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_wind_influence

    Command("Cmd_characters_A2", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21add
    set_current_function("chr_adjust_motion_speed_by_move_to_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(163), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_adjust_motion_speed_by_move_to_speed

    Command("Cmd_characters_A3", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b07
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
#original file addr: 0x21b22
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
#original file addr: 0x21b60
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
#original file addr: 0x21b80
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
#original file addr: 0x21b9f
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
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
#original file addr: 0x21c00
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
#original file addr: 0x21c18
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
#original file addr: 0x21c3c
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
#original file addr: 0x21c49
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
#original file addr: 0x21c69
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
#original file addr: 0x21c84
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
#original file addr: 0x21c91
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
#original file addr: 0x21ca7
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
#original file addr: 0x21cbd
    set_current_function("menu_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_create

    Command("Cmd_menu_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ce2
    set_current_function("menu_additem")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_additem

    Command("AddItemToMenu", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21d02
    set_current_function("menu_open")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_open

    Command("OpenMenu", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21d2c
    set_current_function("menu_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_close

    Command("CloseMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21d42
    set_current_function("menu_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_wait

    Command("Cmd_menu_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21d54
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
#original file addr: 0x21d79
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
#original file addr: 0x21da8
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
#original file addr: 0x21dcd
    set_current_function("effect_set_transform")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform

    Command("Cmd_unknown_5_04", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21e15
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
#original file addr: 0x21e6c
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
#original file addr: 0x21ec3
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
#original file addr: 0x21eed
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
#original file addr: 0x21f08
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
#original file addr: 0x21f3c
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
#original file addr: 0x21f61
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
#original file addr: 0x21fa1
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
#original file addr: 0x21fb7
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
#original file addr: 0x21fd7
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
#original file addr: 0x21ffc
    set_current_function("CROSS_FADE")
    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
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
#original file addr: 0x2203c
    set_current_function("DOF_ON")
    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 137,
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
#original file addr: 0x220ea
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
#original file addr: 0x22120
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
#original file addr: 0x22156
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

    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_2"), INT(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_2"), INT(15)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_2"), INT(2)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_2"), INT(3)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_2"), INT(6)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_2"), INT(10)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("PARAM_2"), INT(5)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_2"), INT(11)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_2"), INT(9)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("PARAM_2"), INT(8)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("PARAM_2"), INT(63)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("PARAM_2"), INT(62)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("PARAM_2"), INT(107)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("PARAM_2"), INT(12)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_2"), INT(13)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("PARAM_2"), INT(7)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("PARAM_2"), INT(14)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("PARAM_2"), INT(101)))
    Command("SetAnimation", [INT(101), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(101), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("PARAM_2"), INT(100)))
    Command("SetAnimation", [INT(100), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(100), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("PARAM_2"), INT(110)))
    Command("SetAnimation", [INT(110), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(110), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("PARAM_2"), INT(103)))
    Command("SetAnimation", [INT(103), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(103), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("PARAM_2"), INT(113)))
    Command("SetAnimation", [INT(113), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(113), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("PARAM_2"), INT(124)))
    Command("SetAnimation", [INT(124), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(124), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("PARAM_2"), INT(125)))
    Command("SetAnimation", [INT(125), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(125), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("PARAM_2"), INT(112)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("PARAM_2"), INT(17)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("PARAM_2"), INT(18)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("PARAM_2"), INT(19)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("PARAM_2"), INT(158)))
    Command("SetAnimation", [INT(158), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(158), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("PARAM_2"), INT(159)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_34")

    JumpWhenFalse("Loc_35", equal(LoadVar("PARAM_2"), INT(149)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_35")

    JumpWhenFalse("Loc_36", equal(LoadVar("PARAM_2"), INT(151)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("PARAM_2"), INT(152)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("PARAM_2"), INT(153)))
    Command("SetAnimation", [INT(153), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(153), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("PARAM_2"), INT(104)))
    Command("SetAnimation", [INT(104), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(104), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(104), INT(2), 'AniHamakiSmokeEff', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_39")

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_2"), INT(20)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("PARAM_2"), INT(22)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_41")

    JumpWhenFalse("Loc_42", equal(LoadVar("PARAM_2"), INT(21)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_2"), INT(23)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("PARAM_2"), INT(24)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_44")

    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniEvBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_3")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x230df
    set_current_function("CHR_SHOW")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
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
#original file addr: 0x2311e
    set_current_function("CHR_ERASE")
    add_struct(
	id = 100,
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
#original file addr: 0x2315d
    set_current_function("CHR_DISABLE")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions CHR_DISABLE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2319c
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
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
#original file addr: 0x23233
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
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
#original file addr: 0x232c2
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EFFECT_PLAY_POS

    CallFunction("effect_play", [LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), INT(0), LoadVar("PARAM_0"), INT(-1)])
    CallFunction("effect_set_transform", [LoadVar("PARAM_12"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_13", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23342
    set_current_function("QuestAddSP")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnQuestAddSP', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestAddSP

    CallFunctionFromAnotherScript("system", "OnQuestAddSP", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23366
    set_current_function("CHR_SET_BIKE_RIDE")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_BIKE_RIDE

    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x233e6
    set_current_function("CHR_RESET_BIKE_RIDE")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'LockBackHair', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(211), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'LockBackHair', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions CHR_RESET_BIKE_RIDE

    CallFunction("chr_set_wind_influence", [LoadVar("PARAM_1"), FLOAT(1.0), INT(0), INT(3)])
    CallFunction("chr_set_dynamic_bone_move_sensitivity", [LoadVar("PARAM_1"), FLOAT(-1.0)])
    CallFunction("chr_detach_chr", [LoadVar("PARAM_0"), LoadVar("PARAM_1")])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniWait', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_1"), INT(10), INT(1)])
    CallFunction("chr_has_ani_function", [LoadVar("PARAM_1"), 'LockBackHair'])
    JumpWhenFalse("Loc_45", LoadResult(0))
    Command("Cmd_characters_D3", [LoadVar("PARAM_1"), 'LockBackHair', INT(0)])

    Label("Loc_45")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x234cb
    set_current_function("Init")
    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['t_mon_l2100', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_l2100'])
    CallFunction("StartMapLoop", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x234f8
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2352e
    set_current_function("StartMapLoop")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions StartMapLoop

    CallFunction("map_start_loop_move", [FLOAT(-25.0), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23552
    set_current_function("StopMapLoop")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions StopMapLoop

    CallFunction("map_reset_loop_move", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2356a
    set_current_function("LPST_setting")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_46", LoadResult(0))

    Label("Loc_46")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2358f
    set_current_function("OBJECT_setting")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_47", LoadResult(0))

    Label("Loc_47")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x235b4
    set_current_function("MoveCar_L2100")
    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_2_2_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

#Instructions MoveCar_L2100

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_2_2_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_2_2_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_2_2_Lane', INT(4), FLOAT(0.8999998569488525)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23941
    set_current_function("EV_04_13_15_ENEMY_LANDING")
    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL00', UNDEF(0x0)],
    )

#Instructions EV_04_13_15_ENEMY_LANDING

    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvAPL00'])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23978
    set_current_function("EV_04_13_15_TANK_FIRE")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EV_04_13_15_TANK_FIRE


    Label("Loc_49")

    JumpWhenFalse("Loc_48", INT(1))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAttack', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAttack', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [LoadVar("PARAM_0")])
    JUMP('Loc_49')

    Label("Loc_48")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a0f
    set_current_function("EV_04_13_15_AF_FIRE")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack11', UNDEF(0x0)],
    )

#Instructions EV_04_13_15_AF_FIRE

    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAttack11'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a5a
    set_current_function("EV_04_13_15_AF_BLADE")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(20.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDash', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack12', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions EV_04_13_15_AF_BLADE

    CallFunction("chr_move_to", [INT(65534), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), FLOAT(20.0), INT(3), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDash', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(65534), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(65534), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAttack12', FLOAT(0.6999998092651367)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(65534), INT(3), INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23b64
    set_current_function("EV_04_13_15_AF_MOVE")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDash', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(20.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions EV_04_13_15_AF_MOVE

    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDash'])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("chr_move_to", [INT(65534), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), FLOAT(20.0), INT(3), INT(0)])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(0.5), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23bf3
    set_current_function("EV_04_13_15_TANK_MOVE")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'roll_r00_45', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'roll_r45_90', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'loc_can00', UNDEF(0x0)],
    )

#Instructions EV_04_13_15_TANK_MOVE

    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("terminate", [INT(65534), INT(2)])
    CallFunction("chr_play_animeclip", [INT(65534), 'roll_r00_45', INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(65534), INT(0)])
    CallFunction("chr_play_animeclip", [INT(65534), 'roll_r45_90', INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(65534), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3003), INT(-2), INT(65534), INT(0), INT(0), INT(5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'loc_can00', INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23d40
    set_current_function("EV_04_13_15_GUNSHIP_MISSILE")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-1.863999843597412), UNDEF(0x0), FLOAT(1.9519996643066406), UNDEF(0x0), FLOAT(9.255996704101562), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.44999992847442627), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-1.9519996643066406), UNDEF(0x0), FLOAT(-20.71099853515625), UNDEF(0x0), FLOAT(93.40298461914062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions EV_04_13_15_GUNSHIP_MISSILE

    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(503), INT(65534), FLOAT(-1.863999843597412), FLOAT(1.9519996643066406), FLOAT(9.255996704101562), INT(15), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.44999992847442627)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(-2), INT(65534), FLOAT(-1.9519996643066406), FLOAT(-20.71099853515625), FLOAT(93.40298461914062), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23e69
    set_current_function("EV_04_13_15_FAR_BTL")
    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-250.0), UNDEF(0x0), FLOAT(250.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-250.0), UNDEF(0x0), FLOAT(250.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EV_04_13_15_FAR_BTL


    Label("Loc_51")

    JumpWhenFalse("Loc_50", INT(1))
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("rand", [FLOAT(-250.0), FLOAT(250.0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("rand", [FLOAT(-50.0), FLOAT(50.0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("rand", [FLOAT(-250.0), FLOAT(250.0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("rand", [FLOAT(0.09999999403953552), FLOAT(0.1499999761581421)])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(-2), add(LoadVar("PARAM_2"), LoadVar("VAR_3")), add(LoadVar("PARAM_1"), LoadVar("VAR_4")), add(LoadVar("PARAM_0"), LoadVar("VAR_5")), INT(0), INT(0), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0)])
    CallFunction("wait", [LoadVar("VAR_6")])
    POP(16)
    JUMP('Loc_51')

    Label("Loc_50")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23fa6
    set_current_function("EV_04_13_15")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(1052), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.996999740600586), UNDEF(0x0), FLOAT(100.1829833984375), UNDEF(0x0), FLOAT(34.88398742675781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0), UNDEF(0x0), FLOAT(16.876998901367188), UNDEF(0x0), FLOAT(23.888999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evbom000', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle/rob0002_00_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'battle/atk_mon1107_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/ev3final__052', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/ev3final__053', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/ev3final__050b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0513', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr5513', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0755', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'rob0002_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'rob0002_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'rob0002_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'rob0002_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), '', UNDEF(0x0), 'mon1107', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), '', UNDEF(0x0), 'mon1107', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), '', UNDEF(0x0), 'mon1107', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'vcar090', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), 'vcar090', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), '', UNDEF(0x0), 'mon1107', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), '', UNDEF(0x0), 'mon1108', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), '', UNDEF(0x0), 'mon1108', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), 'rob0002_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), 'rob0002_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), '', UNDEF(0x0), 'mon1107', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), '', UNDEF(0x0), 'mon1107', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), FLOAT(0.43999993801116943), UNDEF(0x0), FLOAT(0.43999993801116943), UNDEF(0x0), FLOAT(0.43999993801116943), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(0.43999993801116943), UNDEF(0x0), FLOAT(0.43999993801116943), UNDEF(0x0), FLOAT(0.43999993801116943), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.8320000171661377), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-218.93896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(2.8259992599487305), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-219.0799560546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-6.58799934387207), UNDEF(0x0), FLOAT(313.200927734375), UNDEF(0x0), FLOAT(31.34099578857422), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(31.05999755859375), UNDEF(0x0), FLOAT(370.531982421875), UNDEF(0x0), FLOAT(21.097000122070312), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-16.751998901367188), UNDEF(0x0), FLOAT(257.3289794921875), UNDEF(0x0), FLOAT(57.37199401855469), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-37.63299560546875), UNDEF(0x0), FLOAT(327.626953125), UNDEF(0x0), FLOAT(74.739990234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(-53.28099060058594), UNDEF(0x0), FLOAT(356.635009765625), UNDEF(0x0), FLOAT(28.492996215820312), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(21.198997497558594), UNDEF(0x0), FLOAT(277.1259765625), UNDEF(0x0), FLOAT(64.07699584960938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(36.30299377441406), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-41.22898864746094), UNDEF(0x0), FLOAT(355.739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(-59.0369873046875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-1.305999755859375), UNDEF(0x0), FLOAT(8.292999267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-30.858993530273438), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-13.837997436523438), UNDEF(0x0), FLOAT(28.006996154785156), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(5.158998489379883), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.17699432373047), UNDEF(0x0), FLOAT(345.5809326171875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(16.21399688720703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.058998107910156), UNDEF(0x0), FLOAT(336.52490234375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(-46.516998291015625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-0.7839999198913574), UNDEF(0x0), FLOAT(343.7769775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(49.188995361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-14.406997680664062), UNDEF(0x0), FLOAT(332.2589111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), FLOAT(15.71500015258789), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-44.8489990234375), UNDEF(0x0), FLOAT(317.9169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(54.024993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.28498840332031), UNDEF(0x0), FLOAT(20.513999938964844), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-15.868000030517578), UNDEF(0x0), FLOAT(20.87299346923828), UNDEF(0x0), FLOAT(-69.85397338867188), UNDEF(0x0), FLOAT(340.9769287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(36.128997802734375), UNDEF(0x0), FLOAT(20.886993408203125), UNDEF(0x0), FLOAT(-45.375), UNDEF(0x0), FLOAT(356.06298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(9.38699722290039), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-234.57598876953125), UNDEF(0x0), FLOAT(357.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(20.05999755859375), UNDEF(0x0), FLOAT(0.1809999942779541), UNDEF(0x0), FLOAT(-281.9329833984375), UNDEF(0x0), FLOAT(357.0150146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(47.766998291015625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-268.7969970703125), UNDEF(0x0), FLOAT(357.0150146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(58.233001708984375), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-306.5069580078125), UNDEF(0x0), FLOAT(357.0150146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(33.240997314453125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-297.656982421875), UNDEF(0x0), FLOAT(357.0150146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(1.8309998512268066), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-269.281982421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(81), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-6.58799934387207), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(31.34099578857422), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(31.05999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(21.097000122070312), UNDEF(0x0), FLOAT(205.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-16.751998901367188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(57.37199401855469), UNDEF(0x0), FLOAT(207.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-37.63299560546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(74.739990234375), UNDEF(0x0), FLOAT(198.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(-53.28099060058594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(28.492996215820312), UNDEF(0x0), FLOAT(195.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(21.198997497558594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(64.07699584960938), UNDEF(0x0), FLOAT(192.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_ENEMY_LANDING', UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_ENEMY_LANDING', UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_ENEMY_LANDING', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_ENEMY_LANDING', UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_ENEMY_LANDING', UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_ENEMY_LANDING', UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.996999740600586), UNDEF(0x0), FLOAT(2.182999610900879), UNDEF(0x0), FLOAT(34.88398742675781), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.156997680664062), UNDEF(0x0), FLOAT(0.685999870300293), UNDEF(0x0), FLOAT(26.269996643066406), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.59999084472656), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41205), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41245), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.785999298095703), UNDEF(0x0), FLOAT(6.364999771118164), UNDEF(0x0), FLOAT(31.579994201660156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.875), UNDEF(0x0), FLOAT(29.62799835205078), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.397998809814453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.73499870300293), UNDEF(0x0), FLOAT(7.349998474121094), UNDEF(0x0), FLOAT(31.804000854492188), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.834999084472656), UNDEF(0x0), FLOAT(25.147994995117188), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.773998260498047), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(7.519998550415039), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL01', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL01', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(34.46699523925781), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-16.573997497558594), UNDEF(0x0), FLOAT(23.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_AF_FIRE', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.385997772216797), UNDEF(0x0), FLOAT(3.482999801635742), UNDEF(0x0), FLOAT(-14.204998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3689999580383301), UNDEF(0x0), FLOAT(97.14199829101562), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.809999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5850000381469727), UNDEF(0x0), FLOAT(1.6339998245239258), UNDEF(0x0), FLOAT(-16.320999145507812), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.20499998331069946), UNDEF(0x0), FLOAT(109.58798217773438), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.274993896484375), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(56.4739990234375), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-34.739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(70.07598876953125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(23.430999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_TANK_MOVE', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), FLOAT(-8.625999450683594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.893997192382812), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack14', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(11622), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_TANK_FIRE', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(11683), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_TANK_FIRE', UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(11742), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'roll_l00_45', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40556), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL02', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42050), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42051), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.27199995517730713), UNDEF(0x0), FLOAT(1.169999599456787), UNDEF(0x0), FLOAT(-214.094970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8349997997283936), UNDEF(0x0), FLOAT(-3.4519996643066406), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.5839996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7869999408721924), UNDEF(0x0), FLOAT(0.4469999074935913), UNDEF(0x0), FLOAT(-216.14495849609375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.32499992847442627), UNDEF(0x0), FLOAT(5.788000106811523), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1000.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(1.8309998512268066), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-221.572998046875), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_GUNSHIP_MISSILE', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(39.15899658203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(49.70298767089844), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-25.087997436523438), UNDEF(0x0), FLOAT(20.87299346923828), UNDEF(0x0), FLOAT(-43.110992431640625), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-21.26099395751953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(35.60899353027344), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-42.42799377441406), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.602996826171875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(21.198997497558594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(39.722991943359375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_AF_BLADE', UNDEF(0x0), FLOAT(-10.820999145507812), UNDEF(0x0), FLOAT(-0.0019999993965029716), UNDEF(0x0), FLOAT(23.836997985839844), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_AF_MOVE', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(45.115997314453125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL01', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL04', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'loc_can00', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(-44.59199523925781), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-7.399999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(-30.988998413085938), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-20.641998291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.44999992847442627), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_AF_MOVE', UNDEF(0x0), FLOAT(25.21399688720703), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(29.68999481201172), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(16.572998046875), UNDEF(0x0), FLOAT(0.10499998927116394), UNDEF(0x0), FLOAT(-19.884994506835938), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(17.959999084472656), UNDEF(0x0), FLOAT(0.10499998927116394), UNDEF(0x0), FLOAT(-30.43199920654297), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41191), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL02', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.18199998140335083), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(56.93499755859375), UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_GUNSHIP_MISSILE', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5469999313354492), UNDEF(0x0), FLOAT(1.4179997444152832), UNDEF(0x0), FLOAT(-219.26995849609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9169998168945312), UNDEF(0x0), FLOAT(106.7249755859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3879995346069336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.810999870300293), UNDEF(0x0), FLOAT(1.366999626159668), UNDEF(0x0), FLOAT(-219.09295654296875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6769998073577881), UNDEF(0x0), FLOAT(104.32498168945312), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8119993209838867), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40563), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDash', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40564), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDash', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(0.9919998645782471), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.47899627685547), UNDEF(0x0), FLOAT(356.0928955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Traveler', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40135), UNDEF(0x0), 'Huh. Get a load of that...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Traveler', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40136), UNDEF(0x0), 'What in the world...?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(11.017997741699219), UNDEF(0x0), FLOAT(0.0019999993965029716), UNDEF(0x0), FLOAT(-62.08099365234375), UNDEF(0x0), FLOAT(26.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(38.5679931640625), UNDEF(0x0), FLOAT(0.38299989700317383), UNDEF(0x0), FLOAT(-45.93299865722656), UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(49.03399658203125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-83.64297485351562), UNDEF(0x0), FLOAT(21.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(24.04199981689453), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(-74.79299926757812), UNDEF(0x0), FLOAT(22.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40560), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(8.61199951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-219.698974609375), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'Republican Army Soldier', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40560), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40137), UNDEF(0x0), '<C1>This is a mock exercise zone! Evacuate to safety', UNDEF(0x0), INT(10), UNDEF(0x0), 'at once!', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.340000152587891), UNDEF(0x0), FLOAT(4.19999885559082), UNDEF(0x0), FLOAT(55.089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.618000030517578), UNDEF(0x0), FLOAT(44.14299011230469), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.55500030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.173999786376953), UNDEF(0x0), FLOAT(5.608999252319336), UNDEF(0x0), FLOAT(61.43699645996094), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8979997634887695), UNDEF(0x0), FLOAT(34.38299560546875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.416000366210938), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(421.097900390625), UNDEF(0x0), FLOAT(348.6820068359375), UNDEF(0x0), FLOAT(988.935791015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_15_FAR_BTL', UNDEF(0x0), FLOAT(421.097900390625), UNDEF(0x0), FLOAT(248.6820068359375), UNDEF(0x0), FLOAT(988.929931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41451), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL04', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(325.8369140625), UNDEF(0x0), FLOAT(8.084999084472656), UNDEF(0x0), FLOAT(614.427001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(257.2919921875), UNDEF(0x0), FLOAT(7.696998596191406), UNDEF(0x0), FLOAT(679.406982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42050), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42051), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_13_15

    CallFunction("EVENT_BEGIN", [INT(1052)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.996999740600586), FLOAT(100.1829833984375), FLOAT(34.88398742675781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.0), FLOAT(16.876998901367188), FLOAT(23.888999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evbom000', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle/rob0002_00_1', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'battle/atk_mon1107_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'event/ev3final__052', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/ev3final__053', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/ev3final__050b', INT(1)])
    CallFunction("chr_create", [INT(40301), 'chr0513', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr5513', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0755', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40503), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40504), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40505), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40506), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40551), 'rob0002_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'rob0002_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'rob0002_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'rob0002_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40555), '', 'mon1107', INT(0)])
    CallFunction("chr_create", [INT(40556), '', 'mon1107', INT(0)])
    CallFunction("chr_create", [INT(40557), '', 'mon1107', INT(0)])
    CallFunction("chr_create", [INT(40558), 'vcar090', '', INT(0)])
    CallFunction("chr_create", [INT(40559), 'vcar090', '', INT(0)])
    CallFunction("chr_create", [INT(40560), '', 'mon1107', INT(0)])
    CallFunction("chr_create", [INT(40561), '', 'mon1108', INT(0)])
    CallFunction("chr_create", [INT(40562), '', 'mon1108', INT(0)])
    CallFunction("chr_create", [INT(40563), 'rob0002_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40564), 'rob0002_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40565), '', 'mon1107', INT(0)])
    CallFunction("chr_create", [INT(40566), '', 'mon1107', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar040', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40503), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40504), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40505), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40506), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40555), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40556), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40557), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40558), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40559), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40560), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40561), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40562), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40563), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40564), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40565), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40566), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("chr_set_flag", [INT(40501), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40502), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40503), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40504), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40505), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40506), or1(INT(16), INT(8))])
    Command("SetAnimation", [INT(40501), INT(3), 'InitEffPlay', INT(0)])
    Command("SetAnimation", [INT(40502), INT(3), 'InitEffPlay', INT(0)])
    Command("SetAnimation", [INT(40503), INT(3), 'InitEffPlay', INT(0)])
    Command("SetAnimation", [INT(40504), INT(3), 'InitEffPlay', INT(0)])
    Command("SetAnimation", [INT(40505), INT(3), 'InitEffPlay', INT(0)])
    Command("SetAnimation", [INT(40506), INT(3), 'InitEffPlay', INT(0)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL05', INT(0)])
    Command("SetAnimation", [INT(40502), INT(2), 'AniEvAPL05', INT(0)])
    Command("SetAnimation", [INT(40503), INT(2), 'AniEvAPL05', INT(0)])
    Command("SetAnimation", [INT(40504), INT(2), 'AniEvAPL05', INT(0)])
    Command("SetAnimation", [INT(40505), INT(2), 'AniEvAPL05', INT(0)])
    Command("SetAnimation", [INT(40506), INT(2), 'AniEvAPL05', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40501), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40502), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40503), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40504), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40505), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40506), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_flag", [INT(40554), INT(16)])
    CallFunction("chr_set_flag", [INT(40555), INT(16)])
    CallFunction("chr_set_flag", [INT(40556), INT(16)])
    CallFunction("chr_set_flag", [INT(40557), INT(16)])
    CallFunction("chr_set_flag", [INT(40558), INT(16)])
    CallFunction("chr_set_flag", [INT(40559), INT(16)])
    CallFunction("chr_set_flag", [INT(40560), INT(16)])
    CallFunction("chr_set_flag", [INT(40561), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40562), or1(INT(16), INT(8))])
    CallFunction("chr_set_color", [INT(40558), FLOAT(0.43999993801116943), FLOAT(0.43999993801116943), FLOAT(0.43999993801116943), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(40559), FLOAT(0.43999993801116943), FLOAT(0.43999993801116943), FLOAT(0.43999993801116943), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_face", [INT(40301), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_E#M_2#B_0'])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvOdorokiLoop', INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(0.8320000171661377), FLOAT(0.0), FLOAT(-218.93896484375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(2.8259992599487305), FLOAT(0.0), FLOAT(-219.0799560546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(-6.58799934387207), FLOAT(313.200927734375), FLOAT(31.34099578857422), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(31.05999755859375), FLOAT(370.531982421875), FLOAT(21.097000122070312), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(-16.751998901367188), FLOAT(257.3289794921875), FLOAT(57.37199401855469), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-37.63299560546875), FLOAT(327.626953125), FLOAT(74.739990234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(-53.28099060058594), FLOAT(356.635009765625), FLOAT(28.492996215820312), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(21.198997497558594), FLOAT(277.1259765625), FLOAT(64.07699584960938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(36.30299377441406), FLOAT(0.20099997520446777), FLOAT(-41.22898864746094), FLOAT(355.739990234375)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(-59.0369873046875), FLOAT(0.20099997520446777), FLOAT(-1.305999755859375), FLOAT(8.292999267578125)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-30.858993530273438), FLOAT(0.20099997520446777), FLOAT(-13.837997436523438), FLOAT(28.006996154785156)])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(5.158998489379883), FLOAT(0.0), FLOAT(-20.17699432373047), FLOAT(345.5809326171875)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(16.21399688720703), FLOAT(-0.0), FLOAT(-19.058998107910156), FLOAT(336.52490234375)])
    CallFunction("chr_set_pos", [INT(40556), FLOAT(-46.516998291015625), FLOAT(0.20099997520446777), FLOAT(-0.7839999198913574), FLOAT(343.7769775390625)])
    CallFunction("chr_set_pos", [INT(40557), FLOAT(49.188995361328125), FLOAT(-0.0), FLOAT(-14.406997680664062), FLOAT(332.2589111328125)])
    CallFunction("chr_set_pos", [INT(40558), FLOAT(15.71500015258789), FLOAT(0.0), FLOAT(-44.8489990234375), FLOAT(317.9169921875)])
    CallFunction("chr_set_pos", [INT(40559), FLOAT(54.024993896484375), FLOAT(0.0), FLOAT(-41.28498840332031), FLOAT(20.513999938964844)])
    CallFunction("chr_set_pos", [INT(40561), FLOAT(-15.868000030517578), FLOAT(20.87299346923828), FLOAT(-69.85397338867188), FLOAT(340.9769287109375)])
    CallFunction("chr_set_pos", [INT(40562), FLOAT(36.128997802734375), FLOAT(20.886993408203125), FLOAT(-45.375), FLOAT(356.06298828125)])
    CallFunction("chr_set_pos", [INT(40560), FLOAT(9.38699722290039), FLOAT(-0.0), FLOAT(-234.57598876953125), FLOAT(357.0159912109375)])
    CallFunction("chr_set_pos", [INT(40563), FLOAT(20.05999755859375), FLOAT(0.1809999942779541), FLOAT(-281.9329833984375), FLOAT(357.0150146484375)])
    CallFunction("chr_set_pos", [INT(40564), FLOAT(47.766998291015625), FLOAT(0.20099997520446777), FLOAT(-268.7969970703125), FLOAT(357.0150146484375)])
    CallFunction("chr_set_pos", [INT(40565), FLOAT(58.233001708984375), FLOAT(0.20099997520446777), FLOAT(-306.5069580078125), FLOAT(357.0150146484375)])
    CallFunction("chr_set_pos", [INT(40566), FLOAT(33.240997314453125), FLOAT(0.20099997520446777), FLOAT(-297.656982421875), FLOAT(357.0150146484375)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(1.8309998512268066), FLOAT(0.0), FLOAT(-269.281982421875), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("sound_set_voice_volume", [INT(81), FLOAT(-60.0), INT(0)])
    CallFunction("chr_move_to", [INT(40501), FLOAT(-6.58799934387207), FLOAT(0.0), FLOAT(31.34099578857422), FLOAT(200.0), INT(0), INT(64)])
    CallFunction("chr_move_to", [INT(40502), FLOAT(31.05999755859375), FLOAT(0.0), FLOAT(21.097000122070312), FLOAT(205.0), INT(0), INT(64)])
    CallFunction("chr_move_to", [INT(40503), FLOAT(-16.751998901367188), FLOAT(0.0), FLOAT(57.37199401855469), FLOAT(207.0), INT(0), INT(64)])
    CallFunction("chr_move_to", [INT(40504), FLOAT(-37.63299560546875), FLOAT(0.0), FLOAT(74.739990234375), FLOAT(198.0), INT(0), INT(64)])
    CallFunction("chr_move_to", [INT(40505), FLOAT(-53.28099060058594), FLOAT(0.0), FLOAT(28.492996215820312), FLOAT(195.0), INT(0), INT(64)])
    CallFunction("chr_move_to", [INT(40506), FLOAT(21.198997497558594), FLOAT(0.0), FLOAT(64.07699584960938), FLOAT(192.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(1)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), INT(1)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), INT(1)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), INT(1)])
    CallFunction("chr_set_move_easing", [INT(40505), INT(0), INT(1)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), INT(1)])
    Command("Cmd_system_03", [INT(40501), INT(0), 'EV_04_13_15_ENEMY_LANDING', FLOAT(1.799999713897705)])
    Command("Cmd_system_03", [INT(40502), INT(0), 'EV_04_13_15_ENEMY_LANDING', FLOAT(2.0)])
    Command("Cmd_system_03", [INT(40503), INT(0), 'EV_04_13_15_ENEMY_LANDING', FLOAT(1.5)])
    Command("Cmd_system_03", [INT(40504), INT(0), 'EV_04_13_15_ENEMY_LANDING', FLOAT(1.799999713897705)])
    Command("Cmd_system_03", [INT(40505), INT(0), 'EV_04_13_15_ENEMY_LANDING', FLOAT(1.8999996185302734)])
    Command("Cmd_system_03", [INT(40506), INT(0), 'EV_04_13_15_ENEMY_LANDING', FLOAT(1.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(-7.996999740600586), FLOAT(2.182999610900879), FLOAT(34.88398742675781), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.156997680664062), FLOAT(0.685999870300293), FLOAT(26.269996643066406), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(36.59999084472656), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(300.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41205), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41245), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(1), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.785999298095703), FLOAT(6.364999771118164), FLOAT(31.579994201660156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.875), FLOAT(29.62799835205078), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.397998809814453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.73499870300293), FLOAT(7.349998474121094), FLOAT(31.804000854492188), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.834999084472656), FLOAT(25.147994995117188), FLOAT(-5.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(15.773998260498047), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(40501), INT(0), FLOAT(7.519998550415039), INT(18), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.8499999046325684)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(40501), INT(0), FLOAT(7.5), INT(1), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), FLOAT(0.0), '', INT(3)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL01'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(40506), INT(0), FLOAT(7.5), INT(1), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2), FLOAT(0.0), '', INT(3)])
    Command("SetAnimation", [INT(40506), INT(2), 'AniEvAPL01'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(34.46699523925781), FLOAT(0.20099997520446777), FLOAT(-16.573997497558594), FLOAT(23.0), INT(2), INT(0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40551), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(1)])
    Command("Cmd_system_03", [INT(40551), INT(0), 'EV_04_13_15_AF_FIRE'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(14.385997772216797), FLOAT(3.482999801635742), FLOAT(-14.204998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.3689999580383301), FLOAT(97.14199829101562), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.809999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.5850000381469727), FLOAT(1.6339998245239258), FLOAT(-16.320999145507812), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.20499998331069946), FLOAT(109.58798217773438), FLOAT(2.0), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(16.274993896484375), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("chr_curve_reset", [INT(40559)])
    CallFunction("chr_curve_add", [INT(40559), FLOAT(56.4739990234375), FLOAT(0.20099997520446777), FLOAT(-34.739990234375)])
    CallFunction("chr_curve_add", [INT(40559), FLOAT(70.07598876953125), FLOAT(0.20099997520446777), FLOAT(23.430999755859375)])
    CallFunction("chr_curve_to", [INT(40559), FLOAT(20.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40559), INT(0), INT(2)])
    Command("Cmd_system_03", [INT(40559), INT(0), 'EV_04_13_15_TANK_MOVE'])
    CallFunction("chr_move_to", [INT(40558), FLOAT(-8.625999450683594), FLOAT(0.0), FLOAT(-17.893997192382812), FLOAT(20.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40558), INT(0), FLOAT(1.5)])
    Command("SetAnimation", [INT(40554), INT(2), 'AniEvBtlAttack14'])
    CallFunction("sound_play_voice", [INT(65535), INT(11622), FLOAT(-2.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41268), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40555), INT(0), 'EV_04_13_15_TANK_FIRE', INT(2)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_voice", [INT(65535), INT(11683), FLOAT(-2.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    Command("Cmd_system_03", [INT(40557), INT(0), 'EV_04_13_15_TANK_FIRE', FLOAT(2.1999998092651367)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(40558)])
    CallFunction("sound_play_voice", [INT(65535), INT(11742), FLOAT(-2.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("terminate", [INT(40558), INT(2)])
    CallFunction("chr_play_animeclip", [INT(40558), 'roll_l00_45', INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(40556), INT(2), 'AniEvBtlAttack'])
    Command("SetAnimation", [INT(40506), INT(2), 'AniEvAPL03', INT(0)])
    Command("SetAnimation", [INT(40503), INT(2), 'AniEvAPL03', INT(0)])
    Command("SetAnimation", [INT(40504), INT(2), 'AniEvAPL03', INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_61"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40503), LoadResult(0)])

    Label("Loc_61")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_62"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40504), LoadResult(0)])

    Label("Loc_62")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_63"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40506), LoadResult(0)])

    Label("Loc_63")

    CallFunction("sound_stop_se", [INT(41268), INT(1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(40502), INT(2), 'AniEvAPL02'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_play_se", [INT(42050), FLOAT(-3.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42051), FLOAT(3.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.27199995517730713), FLOAT(1.169999599456787), FLOAT(-214.094970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8349997997283936), FLOAT(-3.4519996643066406), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.5839996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.7869999408721924), FLOAT(0.4469999074935913), FLOAT(-216.14495849609375), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.32499992847442627), FLOAT(5.788000106811523), FLOAT(2.0), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1000.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40862), FLOAT(1.8309998512268066), FLOAT(0.0), FLOAT(-221.572998046875), FLOAT(20.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40862), INT(0), INT(2)])
    Command("SetAnimation", [INT(40862), INT(2), 'AniWalk', INT(0), INT(2)])
    Command("Cmd_system_03", [INT(40562), INT(0), 'EV_04_13_15_GUNSHIP_MISSILE'])
    CallFunction("chr_move_to", [INT(40502), FLOAT(39.15899658203125), FLOAT(0.0), FLOAT(49.70298767089844), FLOAT(40.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(40561), FLOAT(-25.087997436523438), FLOAT(20.87299346923828), FLOAT(-43.110992431640625), FLOAT(20.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40561), INT(0), INT(2)])
    CallFunction("chr_move_to", [INT(40503), FLOAT(-21.26099395751953), FLOAT(0.0), FLOAT(35.60899353027344), FLOAT(3.0), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(40504), FLOAT(-42.42799377441406), FLOAT(0.0), FLOAT(40.602996826171875), FLOAT(3.0), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(40506), FLOAT(21.198997497558594), FLOAT(0.0), FLOAT(39.722991943359375), FLOAT(3.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40553), INT(0), 'EV_04_13_15_AF_BLADE', FLOAT(-10.820999145507812), FLOAT(-0.0019999993965029716), FLOAT(23.836997985839844)])
    Command("Cmd_system_03", [INT(40554), INT(0), 'EV_04_13_15_AF_MOVE', FLOAT(0.6999998092651367), FLOAT(0.0), FLOAT(45.115997314453125)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL01'])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(40501), INT(0), FLOAT(7.5), INT(0), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), FLOAT(0.0), '', INT(3)])
    Command("SetAnimation", [INT(40505), INT(2), 'AniEvAPL04'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3003), INT(-2), INT(40558), INT(0), INT(0), INT(5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'loc_can00', INT(3)])
    CallFunction("chr_curve_reset", [INT(40556)])
    CallFunction("chr_curve_add", [INT(40556), FLOAT(-44.59199523925781), FLOAT(0.20099997520446777), FLOAT(-7.399999618530273)])
    CallFunction("chr_curve_add", [INT(40556), FLOAT(-30.988998413085938), FLOAT(0.20099997520446777), FLOAT(-20.641998291015625)])
    CallFunction("chr_curve_to", [INT(40556), FLOAT(15.0), INT(5), INT(1024)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniBackStep'])
    CallFunction("wait", [FLOAT(0.44999992847442627)])
    Command("Cmd_system_03", [INT(40551), INT(0), 'EV_04_13_15_AF_MOVE', FLOAT(25.21399688720703), FLOAT(0.20099997520446777), FLOAT(29.68999481201172)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40555)])
    CallFunction("chr_curve_add", [INT(40555), FLOAT(16.572998046875), FLOAT(0.10499998927116394), FLOAT(-19.884994506835938)])
    CallFunction("chr_curve_add", [INT(40555), FLOAT(17.959999084472656), FLOAT(0.10499998927116394), FLOAT(-30.43199920654297)])
    CallFunction("chr_curve_to", [INT(40555), FLOAT(15.0), INT(5), INT(1024)])
    CallFunction("chr_set_move_easing", [INT(40555), FLOAT(0.5), INT(1)])
    CallFunction("sound_play_se", [INT(41191), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL02'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(40501), FLOAT(0.18199998140335083), FLOAT(0.0), FLOAT(56.93499755859375), FLOAT(25.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_wait_move", [INT(40862)])
    CallFunction("chr_set_animeclip_speed", [INT(40862), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40561), INT(0), 'EV_04_13_15_GUNSHIP_MISSILE'])
    CallFunction("sound_stop_se", [INT(41191), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(1.5469999313354492), FLOAT(1.4179997444152832), FLOAT(-219.26995849609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.9169998168945312), FLOAT(106.7249755859375), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3879995346069336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.810999870300293), FLOAT(1.366999626159668), FLOAT(-219.09295654296875), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.6769998073577881), FLOAT(104.32498168945312), FLOAT(2.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8119993209838867), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40302)])
    CallFunction("chr_look_chr", [INT(40301), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(40302), INT(40501), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40301), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(40302), INT(10), INT(1)])
    CallFunction("chr_set_flag", [INT(40563), INT(16)])
    CallFunction("chr_set_flag", [INT(40564), INT(16)])
    CallFunction("chr_set_flag", [INT(40565), INT(16)])
    CallFunction("chr_set_flag", [INT(40566), INT(16)])
    Command("SetAnimation", [INT(40563), INT(2), 'AniBtlDash'])
    Command("SetAnimation", [INT(40564), INT(2), 'AniBtlDash'])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(0.9919998645782471), FLOAT(0.0), FLOAT(20.47899627685547), FLOAT(356.0928955078125)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(40301), 'Viajante'])
    Command("Cmd_text_06", [INT(40301), '<#E_E#M_2#B_0>', INT(11), INT(40135), 'Hã. Dá uma olhada naquilo...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvHuan'])
    CallFunction("chr_set_display_name", [INT(40302), 'Viajante'])
    Command("Cmd_text_06", [INT(40302), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(40136), 'Mas que diabos...?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(40563), FLOAT(11.017997741699219), FLOAT(0.0019999993965029716), FLOAT(-62.08099365234375), FLOAT(26.0), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40564), FLOAT(38.5679931640625), FLOAT(0.38299989700317383), FLOAT(-45.93299865722656), FLOAT(25.0), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40565), FLOAT(49.03399658203125), FLOAT(0.20099997520446777), FLOAT(-83.64297485351562), FLOAT(21.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40566), FLOAT(24.04199981689453), FLOAT(0.20099997520446777), FLOAT(-74.79299926757812), FLOAT(22.0), INT(1), INT(0)])
    Command("SetAnimation", [INT(40560), INT(2), 'AniWalk', INT(0)])
    CallFunction("chr_move_to", [INT(40560), FLOAT(8.61199951171875), FLOAT(0.0), FLOAT(-219.698974609375), FLOAT(20.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40560), INT(0), FLOAT(1.5)])
    CallFunction("chr_adjust_motion_speed_by_move_to_speed", [INT(40560), FLOAT(0.0), FLOAT(10.0), FLOAT(0.0), FLOAT(3.0)])
    CallFunction("chr_set_move_easing", [INT(40563), INT(0), FLOAT(1.5)])
    CallFunction("chr_set_move_easing", [INT(40564), INT(0), FLOAT(1.5)])
    CallFunction("chr_set_move_easing", [INT(40565), INT(0), FLOAT(1.5)])
    CallFunction("chr_set_move_easing", [INT(40566), INT(0), FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40563), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_stop_se", [INT(40563), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(40560), 'Soldado do Exército Republicano'])
    Command("Cmd_text_06", [INT(40560), '<#E_0#M_0#B_0>', INT(11), INT(40137), '<C1>Esta é uma zona de exercício simulado! Evacuem para', INT(10), 'um local seguro imediatamente!'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(40302), '#E_E#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(40302), INT(0), INT(90), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(40301), '#E_E#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(40301), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(40301), INT(0), INT(90), FLOAT(0.2999999523162842)])
    CallFunction("chr_wait_move", [INT(40560)])
    CallFunction("chr_set_animeclip_speed", [INT(40560), INT(0), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-6.340000152587891), FLOAT(4.19999885559082), FLOAT(55.089996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.618000030517578), FLOAT(44.14299011230469), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.55500030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.173999786376953), FLOAT(5.608999252319336), FLOAT(61.43699645996094), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.8979997634887695), FLOAT(34.38299560546875), FLOAT(3.0), INT(5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(16.416000366210938), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3006), INT(-2), FLOAT(421.097900390625), FLOAT(348.6820068359375), FLOAT(988.935791015625), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40501), INT(0), 'EV_04_13_15_FAR_BTL', FLOAT(421.097900390625), FLOAT(248.6820068359375), FLOAT(988.929931640625)])
    CallFunction("sound_play_se", [INT(41451), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAPL04'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41172), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3005), INT(-2), FLOAT(325.8369140625), FLOAT(8.084999084472656), FLOAT(614.427001953125), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3005), INT(-2), FLOAT(257.2919921875), FLOAT(7.696998596191406), FLOAT(679.406982421875), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(42050), INT(1)])
    CallFunction("sound_stop_se", [INT(42051), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27770
    set_current_function("EV_04_13_15_END")
    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(81), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_13_15_END

    CallFunction("sound_set_voice_volume", [INT(81), FLOAT(0.0), INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x277b5
    set_current_function("QSR201_05_00")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(7145), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.652999877929688), UNDEF(0x0), FLOAT(1.4099998474121094), UNDEF(0x0), FLOAT(16.042999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.026000000536441803), UNDEF(0x0), FLOAT(9.475997924804688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.184999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0725', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar023', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh5005', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(10.782997131347656), UNDEF(0x0), FLOAT(-0.004999998956918716), UNDEF(0x0), FLOAT(6.160999298095703), UNDEF(0x0), FLOAT(359.7669677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(9.720996856689453), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(5.7519989013671875), UNDEF(0x0), FLOAT(358.572998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-0.010999999940395355), UNDEF(0x0), FLOAT(5.309999465942383), UNDEF(0x0), FLOAT(359.4239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(11.395000457763672), UNDEF(0x0), FLOAT(0.007999997586011887), UNDEF(0x0), FLOAT(5.7519989013671875), UNDEF(0x0), FLOAT(4.614999771118164), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(11.989997863769531), UNDEF(0x0), FLOAT(0.02199999988079071), UNDEF(0x0), FLOAT(5.607999801635742), UNDEF(0x0), FLOAT(357.22998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(-0.8829998970031738), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-0.8829998970031738), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(11.78499984741211), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(15.918998718261719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(13.705997467041016), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(14.782997131347656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(11.494998931884766), UNDEF(0x0), FLOAT(0.011999998241662979), UNDEF(0x0), FLOAT(-1.684999942779541), UNDEF(0x0), FLOAT(45.082000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(9.020999908447266), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.1399993896484375), UNDEF(0x0), FLOAT(21.279998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.810997009277344), UNDEF(0x0), FLOAT(1.4089999198913574), UNDEF(0x0), FLOAT(16.016998291015625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2423), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Yes, that's how many microwaves we've procured.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Enough to account for trial and error, even.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'The issue is what degree of modification we can', UNDEF(0x0), INT(10), UNDEF(0x0), 'manage ourselves. It may be necessary to outsource', UNDEF(0x0), INT(10), UNDEF(0x0), 'after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Now that our go-to workshop in the Empire is gone,', UNDEF(0x0), INT(10), UNDEF(0x0), "we'll have to rely on new channels of—", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.587997436523438), UNDEF(0x0), FLOAT(0.6679999828338623), UNDEF(0x0), FLOAT(5.423999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8940000534057617), UNDEF(0x0), FLOAT(178.79595947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.010997772216797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), '(Is that man one of them? I heard the words', UNDEF(0x0), INT(10), UNDEF(0x0), "'procured' and 'microwave'...)", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_0#B_0><K>', UNDEF(0x0), "(Heh. Look at us, hittin' paydirt right out the gate.", UNDEF(0x0), INT(10), UNDEF(0x0), "Can't pick up much of the conversation from here,", UNDEF(0x0), INT(10), UNDEF(0x0), 'though.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "(Either way, it's obviously suspect.", UNDEF(0x0), INT(10), UNDEF(0x0), "We'll just have to step in ourselves.)", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[33333332[autoE2]]#M_0#B_0><K>', UNDEF(0x0), "(Yeah—let's see what he has to say.)", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.305000305175781), UNDEF(0x0), FLOAT(1.0879998207092285), UNDEF(0x0), FLOAT(15.784000396728516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.229999542236328), UNDEF(0x0), FLOAT(11.99599838256836), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.976999282836914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(11.527000427246094), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(9.991996765136719), UNDEF(0x0), FLOAT(359.9989013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(9.680999755859375), UNDEF(0x0), FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(5.230998992919922), UNDEF(0x0), FLOAT(358.572998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(10.375), UNDEF(0x0), FLOAT(-0.010999999940395355), UNDEF(0x0), FLOAT(4.788999557495117), UNDEF(0x0), FLOAT(359.4239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(11.354999542236328), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(5.230998992919922), UNDEF(0x0), FLOAT(4.614999771118164), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(11.949996948242188), UNDEF(0x0), FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(5.086999893188477), UNDEF(0x0), FLOAT(357.22998046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(11.527000427246094), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(11.070999145507812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0><K>', UNDEF(0x0), "Excuse me, we'd like to ask you something...", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#L[7]#G[1]#M[2]#B[7]>', UNDEF(0x0), '...!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.788997650146484), UNDEF(0x0), FLOAT(1.5439996719360352), UNDEF(0x0), FLOAT(15.9739990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5899996757507324), UNDEF(0x0), FLOAT(141.19598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8829998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E[776]#M_2#B_0>', UNDEF(0x0), "Interlopers. We'll continue this over on your side.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.879997253417969), UNDEF(0x0), FLOAT(1.0469999313354492), UNDEF(0x0), FLOAT(10.1719970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.776998519897461), UNDEF(0x0), FLOAT(-4.724998474121094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.513999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(6.059000015258789), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(27.571998596191406), UNDEF(0x0), FLOAT(358.1400146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(9.413997650146484), UNDEF(0x0), FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(5.843999862670898), UNDEF(0x0), FLOAT(357.16796875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(10.074996948242188), UNDEF(0x0), FLOAT(-0.010999999940395355), UNDEF(0x0), FLOAT(5.125), UNDEF(0x0), FLOAT(357.1708984375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(11.409000396728516), UNDEF(0x0), FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(5.576000213623047), UNDEF(0x0), FLOAT(357.18798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(12.003997802734375), UNDEF(0x0), FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(5.416999816894531), UNDEF(0x0), FLOAT(357.1629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L_7#G[1]#M_0#B_0><K>', UNDEF(0x0), 'Ah—wait!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(9.1719970703125), UNDEF(0x0), FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(11.066997528076172), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(9.83599853515625), UNDEF(0x0), FLOAT(-0.011999998241662979), UNDEF(0x0), FLOAT(10.025997161865234), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(10.46999740600586), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(10.977996826171875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(11.066997528076172), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(10.236000061035156), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(5.6959991455078125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(868.3330078125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.729000091552734), UNDEF(0x0), FLOAT(2.571000099182129), UNDEF(0x0), FLOAT(16.81299591064453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8169994354248047), UNDEF(0x0), FLOAT(0.5469999313354492), UNDEF(0x0), FLOAT(41.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.928997039794922), UNDEF(0x0), FLOAT(0.6510000228881836), UNDEF(0x0), FLOAT(15.862998962402344), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(5.083000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.31399917602539), UNDEF(0x0), FLOAT(91.27099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(6.38599967956543), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.315998077392578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.326000213623047), UNDEF(0x0), FLOAT(1.2649998664855957), UNDEF(0x0), FLOAT(11.016998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.26200008392334), UNDEF(0x0), FLOAT(120.39297485351562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Gone without a second thought... That's a red flag, a", UNDEF(0x0), INT(10), UNDEF(0x0), "hundred percent. Guy's no stranger to quick", UNDEF(0x0), INT(10), UNDEF(0x0), 'getaways.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Our earlier hypothesis seems all the more viable now.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaruki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Then let's go after him already!", UNDEF(0x0), INT(10), UNDEF(0x0), 'I can use my bike to—', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40526), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "That won't be necessary. I'll lend you a hand.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40527), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYarukiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.672998428344727), UNDEF(0x0), FLOAT(0.4869999885559082), UNDEF(0x0), FLOAT(10.622997283935547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.496997833251953), UNDEF(0x0), FLOAT(1.6729998588562012), UNDEF(0x0), FLOAT(11.45699691772461), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.625), UNDEF(0x0), FLOAT(1.0299997329711914), UNDEF(0x0), FLOAT(11.197998046875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0><KR>', UNDEF(0x0), 'And you are...?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.10099983215332), UNDEF(0x0), FLOAT(1.5109996795654297), UNDEF(0x0), FLOAT(11.302997589111328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.9029998779296875), UNDEF(0x0), FLOAT(-106.79397583007812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9240000247955322), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), 'Man in Suit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "A member of the CID. But please, don't be alarmed.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'You and I share the same goal here, I wager.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Now get inside, quickly.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.164997100830078), UNDEF(0x0), FLOAT(1.2989997863769531), UNDEF(0x0), FLOAT(11.01199722290039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.456998825073242), UNDEF(0x0), FLOAT(118.44598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0199999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#L_0#G[2]#M[2]#B_0>', UNDEF(0x0), "(I've seen this man somewhere before... Is he not", UNDEF(0x0), INT(10), UNDEF(0x0), "Hubert, former operative of Erebonia's Intelligence", UNDEF(0x0), INT(10), UNDEF(0x0), 'Division?)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), '(I heard he defected to the Republic, only to be', UNDEF(0x0), INT(10), UNDEF(0x0), 'framed by Lechter as a triple agent...)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.413000106811523), UNDEF(0x0), FLOAT(1.1050000190734863), UNDEF(0x0), FLOAT(11.14699935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8969993591308594), UNDEF(0x0), FLOAT(-91.79397583007812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.743999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(21), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSekibarai', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSekibaraiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "My name is Hubert. I'm with the 2nd External", UNDEF(0x0), INT(10), UNDEF(0x0), 'Affairs Division of the CID.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "At the moment, I'm investigating the influx of", UNDEF(0x0), INT(10), UNDEF(0x0), 'criminal syndicates and foreign militants into the', UNDEF(0x0), INT(10), UNDEF(0x0), 'country.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.510997772216797), UNDEF(0x0), FLOAT(1.557999610900879), UNDEF(0x0), FLOAT(11.08599853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.216999053955078), UNDEF(0x0), FLOAT(137.16595458984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M[0]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "All right. In that case, we'll gladly accept your help.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(357.3319091796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(350.4208984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(359.77490234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Hey, now... You sure about this, Rean?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.253997802734375), UNDEF(0x0), FLOAT(1.3829998970031738), UNDEF(0x0), FLOAT(10.965999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.13699722290039), UNDEF(0x0), FLOAT(47.84599304199219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.533999443054199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "It doesn't seem related to the space program or our", UNDEF(0x0), INT(10), UNDEF(0x0), "being invited here, so there's no need to be overly", UNDEF(0x0), INT(10), UNDEF(0x0), 'cagey.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Better to work together than drive an unnecessary', UNDEF(0x0), INT(10), UNDEF(0x0), 'wedge between us.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[3]#M_2#B_0><K>', UNDEF(0x0), 'Right... I do have my reservations about the position', UNDEF(0x0), INT(10), UNDEF(0x0), "we're in...", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "But that's exactly why we should play the long game", UNDEF(0x0), INT(10), UNDEF(0x0), 'and cooperate elsewhere, within reason.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.119998931884766), UNDEF(0x0), FLOAT(1.491999626159668), UNDEF(0x0), FLOAT(11.369998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.222999572753906), UNDEF(0x0), FLOAT(-61.83399963378906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.119999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E[33333332[autoE2]]#M_2#B_0>', UNDEF(0x0), "...Thanks for your understanding. Now, let's hurry.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E[A]#M[2]#B_0><K>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR201_05_00

    CallFunction("EVENT_BEGIN", [INT(7145)])
    CallFunction("camera_lookat", [FLOAT(11.652999877929688), FLOAT(1.4099998474121094), FLOAT(16.042999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.026000000536441803), FLOAT(9.475997924804688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.184999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(8112), '', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0725', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar023', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh5005', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8112), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("StopMapLoop", [])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(20), FLOAT(10.782997131347656), FLOAT(-0.004999998956918716), FLOAT(6.160999298095703), FLOAT(359.7669677734375)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(9.720996856689453), FLOAT(-0.007999997586011887), FLOAT(5.7519989013671875), FLOAT(358.572998046875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(10.414997100830078), FLOAT(-0.010999999940395355), FLOAT(5.309999465942383), FLOAT(359.4239501953125)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(11.395000457763672), FLOAT(0.007999997586011887), FLOAT(5.7519989013671875), FLOAT(4.614999771118164)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(11.989997863769531), FLOAT(0.02199999988079071), FLOAT(5.607999801635742), FLOAT(357.22998046875)])
    CallFunction("chr_set_pos", [INT(8112), FLOAT(-0.8829998970031738), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40863), FLOAT(-0.8829998970031738), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(11.78499984741211), FLOAT(-0.0), FLOAT(15.918998718261719), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(13.705997467041016), FLOAT(0.0), FLOAT(14.782997131347656), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(11.494998931884766), FLOAT(0.011999998241662979), FLOAT(-1.684999942779541), FLOAT(45.082000732421875)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(9.020999908447266), FLOAT(-0.0), FLOAT(-2.1399993896484375), FLOAT(21.279998779296875)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvPhoneTalkLoop'])
    CallFunction("chr_look_chr", [INT(20), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(40451), INT(0)])
    CallFunction("CHR_ERASE", [INT(8112)])
    CallFunction("CHR_ERASE", [INT(40863)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(11.810997009277344), FLOAT(1.4089999198913574), FLOAT(16.016998291015625), INT(20), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("SOUND_PLAY_BGM", [INT(2423), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_YES", [INT(40451), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_display_name", [INT(40451), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(40451), '<#E_2#M_2#B_0>', 'Sim, essa é a quantidade de micro-ondas que adquirimos.', INT(10), 'Suficiente até para cobrir tentativa e erro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40451), '<#E[3]#M_2#B_0>', 'A questão é que grau de modificação conseguimos', INT(10), 'fazer nós mesmos. Pode ser necessário terceirizar,', INT(10), 'afinal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40451), '<#E_2#M_2#B_0>', 'Agora que nossa oficina de confiança no Império se foi,', INT(10), 'teremos que contar com novos canais de—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40451), ''])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.587997436523438), FLOAT(0.6679999828338623), FLOAT(5.423999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.8940000534057617), FLOAT(178.79595947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.010997772216797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(63), '<#E_2#M_2#B_0><K>', '(Aquele homem é um deles? Ouvi as palavras', INT(10), '"adquirimos" e "micro-ondas"...)'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_0#B_0><K>', '(Heh. Olha só a gente, tirando a sorte grande logo de cara.', INT(10), 'Não dá pra pegar muito da conversa daqui,', INT(10), 'no entanto.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_2#M_2#B_0><K>', '(De qualquer forma, é obviamente suspeito.', INT(10), 'Vamos ter que intervir nós mesmos.)'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(20), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E[33333332[autoE2]]#M_0#B_0><K>', '(Sim—vamos ver o que ele tem a dizer.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(12.305000305175781), FLOAT(1.0879998207092285), FLOAT(15.784000396728516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.229999542236328), FLOAT(11.99599838256836), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.976999282836914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(40862), INT(16)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(11.527000427246094), FLOAT(0.009999997913837433), FLOAT(9.991996765136719), FLOAT(359.9989013671875)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(9.680999755859375), FLOAT(-0.006999999284744263), FLOAT(5.230998992919922), FLOAT(358.572998046875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(10.375), FLOAT(-0.010999999940395355), FLOAT(4.788999557495117), FLOAT(359.4239501953125)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(11.354999542236328), FLOAT(0.0059999991208314896), FLOAT(5.230998992919922), FLOAT(4.614999771118164)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(11.949996948242188), FLOAT(0.018999993801116943), FLOAT(5.086999893188477), FLOAT(357.22998046875)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvWait', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvWait', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvWait', INT(0), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(20), FLOAT(11.527000427246094), FLOAT(0.009999997913837433), FLOAT(11.070999145507812), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_wait_move", [INT(20)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0><K>', 'Com licença, gostaríamos de perguntar uma coisa...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40451), FLOAT(0.0), FLOAT(-20.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_display_name", [INT(40451), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(40451), '<#L[7]#G[1]#M[2]#B[7]>', '...!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40451), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(11.788997650146484), FLOAT(1.5439996719360352), FLOAT(15.9739990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.5899996757507324), FLOAT(141.19598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8829998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(40451), '<#E[776]#M_2#B_0>', 'Intrusos. Continuaremos isso do seu lado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40451), ''])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvPhoneTalkEnd', INT(-1), FLOAT(1.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(8.879997253417969), FLOAT(1.0469999313354492), FLOAT(10.1719970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.776998519897461), FLOAT(-4.724998474121094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.513999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40451)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(6.059000015258789), FLOAT(-0.0), FLOAT(27.571998596191406), FLOAT(358.1400146484375)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(9.413997650146484), FLOAT(-0.006999999284744263), FLOAT(5.843999862670898), FLOAT(357.16796875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(10.074996948242188), FLOAT(-0.010999999940395355), FLOAT(5.125), FLOAT(357.1708984375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(11.409000396728516), FLOAT(0.0059999991208314896), FLOAT(5.576000213623047), FLOAT(357.18798828125)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(12.003997802734375), FLOAT(0.018999993801116943), FLOAT(5.416999816894531), FLOAT(357.1629638671875)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvGoureiLoop'])
    CallFunction("chr_look_chr", [INT(20), INT(40862), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(40862), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(40862), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(40862), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(40862), INT(0)])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(20), '<#L_7#G[1]#M_0#B_0><K>', 'Ah—espere!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40510), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(21), FLOAT(9.1719970703125), FLOAT(-0.003999998793005943), FLOAT(11.066997528076172), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(22), FLOAT(9.83599853515625), FLOAT(-0.011999998241662979), FLOAT(10.025997161865234), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(63), FLOAT(10.46999740600586), FLOAT(-0.009999997913837433), FLOAT(10.977996826171875), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(169), FLOAT(11.066997528076172), FLOAT(0.019999995827674866), FLOAT(10.236000061035156), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_64"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(21), LoadResult(0)])

    Label("Loc_64")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(22), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(63), LoadResult(0)])

    Label("Loc_66")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_67"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(169), LoadResult(0)])

    Label("Loc_67")

    CallFunction("chr_move_to", [INT(40862), FLOAT(5.6959991455078125), FLOAT(0.0), FLOAT(868.3330078125), multiply(FLOAT(4.0), INT(2)), INT(1), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.729000091552734), FLOAT(2.571000099182129), FLOAT(16.81299591064453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.8169994354248047), FLOAT(0.5469999313354492), FLOAT(41.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.928997039794922), FLOAT(0.6510000228881836), FLOAT(15.862998962402344), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(8112), FLOAT(5.083000183105469), FLOAT(0.0), FLOAT(11.31399917602539), FLOAT(91.27099609375)])
    CallFunction("chr_set_pos", [INT(40863), FLOAT(6.38599967956543), FLOAT(0.0), FLOAT(10.315998077392578), FLOAT(0.0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("sound_play_se", [INT(40562), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvGoureiEnd'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.326000213623047), FLOAT(1.2649998664855957), FLOAT(11.016998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.26200008392334), FLOAT(120.39297485351562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6009998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(63), '<#E_2#M_2#B_0>', 'Foi embora sem pensar duas vezes... Isso é um sinal', INT(10), 'de alerta, cem por cento. O cara tá acostumado', INT(10), 'com fugas rápidas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_2#M_2#B_0>', 'Nossa hipótese anterior parece ainda mais viável agora.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvYaruki'])
    Command("Cmd_text_06", [INT(22), '<#E_6#M_2#B_0>', 'Então vamos atrás dele logo!', INT(10), 'Eu posso usar minha moto para—'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(40507), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("CHR_SHOW", [INT(40863)])
    CallFunction("CHR_SHOW", [INT(8112)])
    CallFunction("sound_stop_se", [INT(40507), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40526), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_look_chr", [INT(8112), INT(20), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(8112), 'Voz'])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0>', 'Isso não será necessário. Eu darei uma ajuda.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(8112), ''])
    CallFunction("sound_play_se", [INT(40527), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvYarukiEnd'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("chr_look_chr", [INT(20), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(22), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(22), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [INT(63), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(63), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(21), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(21), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(169), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(169), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.672998428344727), FLOAT(0.4869999885559082), FLOAT(10.622997283935547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.496997833251953), FLOAT(1.6729998588562012), FLOAT(11.45699691772461), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.625), FLOAT(1.0299997329711914), FLOAT(11.197998046875), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(40863), INT(16)])
    CallFunction("chr_turn_to_chr", [INT(20), INT(8112), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(63), INT(8112), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(21), INT(8112), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(169), INT(8112), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0><KR>', 'E você é...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.10099983215332), FLOAT(1.5109996795654297), FLOAT(11.302997589111328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.9029998779296875), FLOAT(-106.79397583007812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9240000247955322), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvTeburi'])
    CallFunction("chr_set_display_name", [INT(8112), 'Homem de Terno'])
    Command("Cmd_text_06", [INT(8112), '<#E[3]#M_2#B_0>', 'Um membro da CID. Mas, por favor, não se alarmem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0>', 'Aposto que compartilhamos o mesmo objetivo aqui.', INT(10), 'Agora entrem, rápido.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8112), ''])
    CallFunction("camera_lookat", [FLOAT(9.164997100830078), FLOAT(1.2989997863769531), FLOAT(11.01199722290039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.456998825073242), FLOAT(118.44598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0199999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#L_0#G[2]#M_2#B_0'])
    CallFunction("EMO_PA", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(21), '<#L_0#G[2]#M[2]#B_0>', '(Já vi esse homem em algum lugar... Ele não é o Hubert,', INT(10), 'ex-agente da Divisão de Inteligência de Erebonia?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_2#M[2]#B_0>', '(Ouvi dizer que ele desertou para a República, só pra ser', INT(10), 'incriminado pelo Lechter como um agente triplo...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(5.413000106811523), FLOAT(1.1050000190734863), FLOAT(11.14699935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8969993591308594), FLOAT(-91.79397583007812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.743999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8112), INT(21), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(8112), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(8112), FLOAT(0.5)])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvSekibarai', FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    CallFunction("chr_look_chr", [INT(8112), INT(20), FLOAT(0.5)])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvSekibaraiEnd'])
    Command("Cmd_text_06", [INT(8112), '<#E_0#M_2#B_0>', 'Meu nome é Hubert. Estou com a 2ª Divisão de Assuntos', INT(10), 'Externos da CID.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0>', 'No momento, estou investigando o fluxo de', INT(10), 'sindicatos criminosos e militantes estrangeiros no', INT(10), 'país.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.510997772216797), FLOAT(1.557999610900879), FLOAT(11.08599853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.216999053955078), FLOAT(137.16595458984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M[0]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0>', 'Certo. Nesse caso, aceitaremos sua ajuda de bom grado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(169), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(20), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(21), FLOAT(357.3319091796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(63), FLOAT(350.4208984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(169), FLOAT(359.77490234375), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0><K>', 'Ei, espera... Tem certeza disso, Rean?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(11.253997802734375), FLOAT(1.3829998970031738), FLOAT(10.965999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.13699722290039), FLOAT(47.84599304199219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.533999443054199), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_0#B_0>', 'Não parece relacionado ao programa espacial ou ao nosso', INT(10), 'convite para vir aqui, então não precisa ter tanta', INT(10), 'cautela.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'Melhor trabalharmos juntos do que criar um atrito', INT(10), 'desnecessário entre nós.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(169), '<#E[3]#M_2#B_0><K>', 'Certo... Eu tenho minhas ressalvas sobre a posição', INT(10), 'em que estamos...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_2#M_2#B_0><K>', 'Mas é exatamente por isso que devemos pensar a longo', INT(10), 'prazo e cooperar em outro lugar, dentro do razoável.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.119998931884766), FLOAT(1.491999626159668), FLOAT(11.369998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.222999572753906), FLOAT(-61.83399963378906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.119999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_YES", [INT(8112), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(8112), '<#E[33333332[autoE2]]#M_2#B_0>', '...Obrigado pela compreensão. Agora, vamos logo.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(21), '<#E[A]#M[2]#B_0><K>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a374
    set_current_function("QSR201_05_00_END")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR201_05_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a3c5
    set_current_function("QSR201_05_01")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(7146), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.006988525390625), UNDEF(0x0), FLOAT(1.5039997100830078), UNDEF(0x0), FLOAT(235.22698974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-64.56698608398438), UNDEF(0x0), FLOAT(1.7249999046325684), UNDEF(0x0), FLOAT(232.87896728515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar062', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar062', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar023', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'g00obj02b', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'g00obj02b', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'g00obj02b', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachE09kmo08LeftHand', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40040', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-45.96699523925781), UNDEF(0x0), FLOAT(0.5289998054504395), UNDEF(0x0), FLOAT(242.011962890625), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-45.62699890136719), UNDEF(0x0), FLOAT(0.6189999580383301), UNDEF(0x0), FLOAT(243.14794921875), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-44.95799255371094), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(240.989990234375), UNDEF(0x0), FLOAT(227.27899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-45.506988525390625), UNDEF(0x0), FLOAT(0.7119998931884766), UNDEF(0x0), FLOAT(244.29400634765625), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-44.305999755859375), UNDEF(0x0), FLOAT(0.5409998893737793), UNDEF(0x0), FLOAT(242.71697998046875), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(-43.21099853515625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.44195556640625), UNDEF(0x0), FLOAT(227.1209716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-50.93499755859375), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(237.46697998046875), UNDEF(0x0), FLOAT(130.5489501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-50.79798889160156), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(235.95794677734375), UNDEF(0x0), FLOAT(322.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-51.485992431640625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(236.63995361328125), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-49.118988037109375), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(234.656982421875), UNDEF(0x0), FLOAT(140.07696533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-47.78199768066406), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(238.16094970703125), UNDEF(0x0), FLOAT(275.843994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-48.88299560546875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(238.33099365234375), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-51.04499816894531), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(232.88800048828125), UNDEF(0x0), FLOAT(113.95199584960938), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-37.30499267578125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(249.67999267578125), UNDEF(0x0), FLOAT(226.4599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-41.73500061035156), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(234.2869873046875), UNDEF(0x0), FLOAT(358.2059326171875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), FLOAT(-51.589996337890625), UNDEF(0x0), FLOAT(0.869999885559082), UNDEF(0x0), FLOAT(229.57598876953125), UNDEF(0x0), FLOAT(287.281982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), FLOAT(-34.813995361328125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(251.75799560546875), UNDEF(0x0), FLOAT(260.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-45.80699157714844), UNDEF(0x0), FLOAT(0.30799996852874756), UNDEF(0x0), FLOAT(233.4219970703125), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-46.61000061035156), UNDEF(0x0), FLOAT(0.30799996852874756), UNDEF(0x0), FLOAT(230.86700439453125), UNDEF(0x0), FLOAT(355.364990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-49.52398681640625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(232.06195068359375), UNDEF(0x0), FLOAT(18.152000427246094), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(-46.70500183105469), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(235.50799560546875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(-47.62998962402344), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(232.7559814453125), UNDEF(0x0), FLOAT(100.20098876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.54899597167969), UNDEF(0x0), FLOAT(0.992999792098999), UNDEF(0x0), FLOAT(237.4739990234375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-49.02699279785156), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.3800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-58.537994384765625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(239.10595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5034), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-2.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.1619873046875), UNDEF(0x0), FLOAT(1.4109997749328613), UNDEF(0x0), FLOAT(236.2359619140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.840999603271484), UNDEF(0x0), FLOAT(158.6829833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.807999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.43598937988281), UNDEF(0x0), FLOAT(1.4109997749328613), UNDEF(0x0), FLOAT(236.1300048828125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-50.79798889160156), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(235.95794677734375), UNDEF(0x0), FLOAT(37.61799621582031), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-51.485992431640625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(236.63995361328125), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Going by the number of parts, we should be able to', UNDEF(0x0), INT(10), UNDEF(0x0), 'make enough to run a test operation with each unit.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Then, once we get some results, we can use a dummy', UNDEF(0x0), INT(10), UNDEF(0x0), 'company for even larger-scale procurement...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "That'll bring us one step closer to Marduk's advanced", UNDEF(0x0), INT(10), UNDEF(0x0), 'technology.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Or better yet, to the weapon that woman uses, if we', UNDEF(0x0), INT(10), UNDEF(0x0), 'play our cards right.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62992), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'As for the prototyping, I have a few engineers in', UNDEF(0x0), INT(10), UNDEF(0x0), 'mind who should be up to the task—', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L_0#G[3]#M_0#B_0><KR>', UNDEF(0x0), 'Stop right there!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'So you really are developing illegal arms. Not for', UNDEF(0x0), INT(10), UNDEF(0x0), 'long, though, if the guild has something to say', UNDEF(0x0), INT(10), UNDEF(0x0), 'about it.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-45.3699951171875), UNDEF(0x0), FLOAT(0.5749998092651367), UNDEF(0x0), FLOAT(241.36297607421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.59599304199219), UNDEF(0x0), FLOAT(0.9210000038146973), UNDEF(0x0), FLOAT(237.88800048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-45.69898986816406), UNDEF(0x0), FLOAT(1.1339998245239258), UNDEF(0x0), FLOAT(241.823974609375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachE09kmo08LeftHand', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-45.86399841308594), UNDEF(0x0), FLOAT(1.6389999389648438), UNDEF(0x0), FLOAT(242.01898193359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.337997436523438), UNDEF(0x0), FLOAT(55.243988037109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5629997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "We've been looking into your mass purchasing of", UNDEF(0x0), INT(10), UNDEF(0x0), 'orbal appliances over in Basel.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "And it's plain to see that your reasons for it are", UNDEF(0x0), INT(10), UNDEF(0x0), 'against the law!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "We'll be happy to hear the details from you directly.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Just as our analyst predicted... You have some nerve,', UNDEF(0x0), INT(10), UNDEF(0x0), 'pulling this now of all times.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "It's a crisis management concern we can't afford to", UNDEF(0x0), INT(10), UNDEF(0x0), 'overlook.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.623992919921875), UNDEF(0x0), FLOAT(1.5049996376037598), UNDEF(0x0), FLOAT(238.3280029296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2899999618530273), UNDEF(0x0), FLOAT(159.58294677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-51.12998962402344), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(237.7669677734375), UNDEF(0x0), FLOAT(47.53599548339844), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(62995), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(62994), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41052), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.84599304199219), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(238.48699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.563995361328125), UNDEF(0x0), FLOAT(1.2369999885559082), UNDEF(0x0), FLOAT(239.333984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.95599365234375), UNDEF(0x0), FLOAT(1.25600004196167), UNDEF(0x0), FLOAT(238.67999267578125), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41266), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-45.26100158691406), UNDEF(0x0), FLOAT(1.559999942779541), UNDEF(0x0), FLOAT(242.302978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.257999420166016), UNDEF(0x0), FLOAT(-6.815999984741211), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3919992446899414), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#L_7#G[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'Those weapons...!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Hold up. Don't tell me you guys are—?!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-51.29998779296875), UNDEF(0x0), FLOAT(1.5749998092651367), UNDEF(0x0), FLOAT(236.35699462890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.609996795654297), UNDEF(0x0), FLOAT(-77.39498901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7599997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-44.95899963378906), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.94195556640625), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-44.19999694824219), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.62298583984375), UNDEF(0x0), FLOAT(220.6719970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-43.05799865722656), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(241.468994140625), UNDEF(0x0), FLOAT(238.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-45.92999267578125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.907958984375), UNDEF(0x0), FLOAT(208.4759521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-43.183990478515625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(243.36199951171875), UNDEF(0x0), FLOAT(230.14996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(-42.03999328613281), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(243.19500732421875), UNDEF(0x0), FLOAT(227.1209716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62992), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Hmph. So you sniffed us out... But that doesn't mean", UNDEF(0x0), INT(10), UNDEF(0x0), "we're just going to hand these over!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Whether it's you outsiders or the CID—we won't", UNDEF(0x0), INT(10), UNDEF(0x0), 'show any mercy!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.56700134277344), UNDEF(0x0), FLOAT(1.182999610900879), UNDEF(0x0), FLOAT(239.13494873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.010000228881836), UNDEF(0x0), FLOAT(-149.15496826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.977998733520508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_6#M_0#B_0><KR>', UNDEF(0x0), 'These men seem like professionals.', UNDEF(0x0), INT(10), UNDEF(0x0), "Don't go easy on them for a second!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), 'Everyone', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Right!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR201_05_01

    CallFunction("EVENT_BEGIN", [INT(7146)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-50.006988525390625), FLOAT(1.5039997100830078), FLOAT(235.22698974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-64.56698608398438), FLOAT(1.7249999046325684), FLOAT(232.87896728515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(8112), '', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar062', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar062', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar023', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'g00obj02b', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'g00obj02b', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'g00obj02b', '', INT(0)])
    CallFunction("chr_create", [INT(40804), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40805), 'g00obj02', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8112), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62995), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62996), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40804), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40805), INT(0), INT(0)])
    CallFunction("StopMapLoop", [])
    CallFunction("CHR_ERASE", [INT(62990)])
    Command("SetAnimation", [INT(62990), INT(3), 'AniAttachE09kmo08LeftHand', FLOAT(0.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEv40040', FLOAT(0.0), FLOAT(1.0), INT(64)])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8112), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-45.96699523925781), FLOAT(0.5289998054504395), FLOAT(242.011962890625), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-45.62699890136719), FLOAT(0.6189999580383301), FLOAT(243.14794921875), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-44.95799255371094), FLOAT(0.20099997520446777), FLOAT(240.989990234375), FLOAT(227.27899169921875)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-45.506988525390625), FLOAT(0.7119998931884766), FLOAT(244.29400634765625), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-44.305999755859375), FLOAT(0.5409998893737793), FLOAT(242.71697998046875), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(8112), FLOAT(-43.21099853515625), FLOAT(0.20099997520446777), FLOAT(242.44195556640625), FLOAT(227.1209716796875)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-50.93499755859375), FLOAT(0.20099997520446777), FLOAT(237.46697998046875), FLOAT(130.5489501953125)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-50.79798889160156), FLOAT(0.20099997520446777), FLOAT(235.95794677734375), FLOAT(322.3919677734375)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-51.485992431640625), FLOAT(0.20099997520446777), FLOAT(236.63995361328125), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-49.118988037109375), FLOAT(0.20099997520446777), FLOAT(234.656982421875), FLOAT(140.07696533203125)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-47.78199768066406), FLOAT(0.20099997520446777), FLOAT(238.16094970703125), FLOAT(275.843994140625)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-48.88299560546875), FLOAT(0.20099997520446777), FLOAT(238.33099365234375), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-51.04499816894531), FLOAT(0.20099997520446777), FLOAT(232.88800048828125), FLOAT(113.95199584960938)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(-37.30499267578125), FLOAT(0.20099997520446777), FLOAT(249.67999267578125), FLOAT(226.4599609375)])
    CallFunction("chr_set_pos", [INT(40863), FLOAT(-41.73500061035156), FLOAT(0.20099997520446777), FLOAT(234.2869873046875), FLOAT(358.2059326171875)])
    CallFunction("chr_set_pos", [INT(40864), FLOAT(-51.589996337890625), FLOAT(0.869999885559082), FLOAT(229.57598876953125), FLOAT(287.281982421875)])
    CallFunction("chr_set_pos", [INT(40865), FLOAT(-34.813995361328125), FLOAT(0.20099997520446777), FLOAT(251.75799560546875), FLOAT(260.0159912109375)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-45.80699157714844), FLOAT(0.30799996852874756), FLOAT(233.4219970703125), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-46.61000061035156), FLOAT(0.30799996852874756), FLOAT(230.86700439453125), FLOAT(355.364990234375)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-49.52398681640625), FLOAT(0.20099997520446777), FLOAT(232.06195068359375), FLOAT(18.152000427246094)])
    CallFunction("chr_set_pos", [INT(40804), FLOAT(-46.70500183105469), FLOAT(0.20099997520446777), FLOAT(235.50799560546875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40805), FLOAT(-47.62998962402344), FLOAT(0.20099997520446777), FLOAT(232.7559814453125), FLOAT(100.20098876953125)])
    CallFunction("CHR_ERASE", [INT(20)])
    CallFunction("CHR_ERASE", [INT(21)])
    CallFunction("CHR_ERASE", [INT(22)])
    CallFunction("CHR_ERASE", [INT(63)])
    CallFunction("CHR_ERASE", [INT(169)])
    CallFunction("CHR_ERASE", [INT(8112)])
    CallFunction("CHR_ERASE", [INT(40865)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(62991), INT(62992), INT(0)])
    CallFunction("chr_look_chr", [INT(62992), INT(62991), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-50.54899597167969), FLOAT(0.992999792098999), FLOAT(237.4739990234375), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_curve_reset", [INT(40862)])
    CallFunction("chr_curve_add", [INT(40862), FLOAT(-49.02699279785156), FLOAT(0.20099997520446777), FLOAT(242.3800048828125)])
    CallFunction("chr_curve_add", [INT(40862), FLOAT(-58.537994384765625), FLOAT(0.20099997520446777), FLOAT(239.10595703125)])
    CallFunction("chr_curve_to", [INT(40862), multiply(FLOAT(4.0), FLOAT(1.799999713897705)), INT(2), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40862), INT(0), INT(2)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvTeburi'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("SOUND_PLAY_BGM", [INT(5034), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_play_se", [INT(40563), FLOAT(-2.5), INT(1), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(62991), INT(40862), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62992), INT(40862), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-50.1619873046875), FLOAT(1.4109997749328613), FLOAT(236.2359619140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.840999603271484), FLOAT(158.6829833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.807999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-50.43598937988281), FLOAT(1.4109997749328613), FLOAT(236.1300048828125), INT(20), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-50.79798889160156), FLOAT(0.20099997520446777), FLOAT(235.95794677734375), FLOAT(37.61799621582031)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-51.485992431640625), FLOAT(0.20099997520446777), FLOAT(236.63995361328125), FLOAT(90.0)])
    CallFunction("chr_look_chr", [INT(62991), INT(62990), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(62992), INT(62990), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(62990)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_display_name", [INT(62990), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(62990), '<#E_0#M_0#B_0>', 'Pelo número de peças, devemos ser capazes de fazer o', INT(10), 'suficiente para um teste operacional com cada unidade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62990), '<#E_2#M_2#B_0>', 'Então, assim que tivermos resultados, podemos usar uma', INT(10), 'empresa de fachada para compras em maior escala...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvUdegumi'])
    CallFunction("chr_set_display_name", [INT(62991), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(62991), '<#E[3]#M_2#B_0>', 'Isso nos deixará um passo mais perto da tecnologia', INT(10), 'avançada da Marduk.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62991), '<#E_2#M_2#B_0>', 'Ou melhor ainda, da arma que aquela mulher usa,', INT(10), 'se jogarmos nossas cartas direito.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62991), ''])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvTeburi'])
    CallFunction("chr_set_display_name", [INT(62992), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(62992), '<#E_2#M_2#B_0>', 'Quanto à prototipagem, tenho alguns engenheiros em', INT(10), 'mente que devem dar conta do recado—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62992), ''])
    CallFunction("CHR_SHOW", [INT(20)])
    CallFunction("CHR_SHOW", [INT(21)])
    CallFunction("CHR_SHOW", [INT(22)])
    CallFunction("CHR_SHOW", [INT(63)])
    CallFunction("CHR_SHOW", [INT(169)])
    CallFunction("CHR_SHOW", [INT(8112)])
    CallFunction("CHR_SHOW", [INT(40865)])
    CallFunction("chr_look_chr", [INT(20), INT(62995), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(62995), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(62995), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(62995), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(62995), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8112), INT(62995), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#L_0#G[3]#M_0#B_0><KR>', 'Pare aí mesmo!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(63), '<#E_6#M_2#B_0><KR>', 'Então vocês estão mesmo desenvolvendo armas ilegais.', INT(10), 'Mas não por muito tempo, se a guilda tiver algo a', INT(10), 'dizer sobre isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(62990), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62991), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62992), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62993), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62994), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62995), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62996), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62990), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62990), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(62991), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62991), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(62992), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62992), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(62993), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62993), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(62994), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62994), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(62995), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62995), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(62996), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62996), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-45.3699951171875), FLOAT(0.5749998092651367), FLOAT(241.36297607421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-50.59599304199219), FLOAT(0.9210000038146973), FLOAT(237.88800048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-45.69898986816406), FLOAT(1.1339998245239258), FLOAT(241.823974609375), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("chr_turn_to_chr", [INT(62990), INT(20), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62991), INT(20), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62992), INT(20), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62993), INT(20), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62994), INT(20), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62995), INT(20), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62996), INT(20), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(62990), INT(3), 'AniDetachE09kmo08LeftHand', FLOAT(0.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniWait', FLOAT(0.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-45.86399841308594), FLOAT(1.6389999389648438), FLOAT(242.01898193359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.337997436523438), FLOAT(55.243988037109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5629997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(169), '<#E[3]#M_2#B_0>', 'Estivemos investigando sua compra em massa de', INT(10), 'eletrodomésticos orbais lá em Basel.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_2#M_2#B_0>', 'E está na cara que os seus motivos para isso são', INT(10), 'contra a lei!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_2#M_2#B_0>', 'Ficaremos felizes em ouvir os detalhes diretamente de vocês.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(8112), '<#E[3]#M_2#B_0>', 'Como nosso analista previu... Vocês têm muita coragem', INT(10), 'de fazer isso logo agora.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0>', 'É uma questão de gestão de crise que não podemos', INT(10), 'nos dar ao luxo de ignorar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-48.623992919921875), FLOAT(1.5049996376037598), FLOAT(238.3280029296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.2899999618530273), FLOAT(159.58294677734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.25), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-51.12998962402344), FLOAT(0.20099997520446777), FLOAT(237.7669677734375), FLOAT(47.53599548339844)])
    CallFunction("chr_look_chr", [INT(62990), INT(62991), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62991), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62992), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62993), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62994), INT(62995), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62995), INT(62994), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62996), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(62990), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62991), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62992), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62993), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62994), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62995), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62996), INT(20), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62995), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41052), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-48.84599304199219), FLOAT(1.5349998474121094), FLOAT(238.48699951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-47.563995361328125), FLOAT(1.2369999885559082), FLOAT(239.333984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-48.95599365234375), FLOAT(1.25600004196167), FLOAT(238.67999267578125), INT(2), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(41266), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-45.26100158691406), FLOAT(1.559999942779541), FLOAT(242.302978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.257999420166016), FLOAT(-6.815999984741211), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3919992446899414), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuanEnd'])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_face", [INT(20), '#L_7#G[1]#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_E#M_2#B_0'])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("EMO_BIKKURI", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(8112), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiFEnd'])
    Command("Cmd_text_06", [INT(63), '<#L_7#G[3]#M_2#B_0>', 'Aquelas armas...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0>', 'Espera aí. Não me digam que vocês são—?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-51.29998779296875), FLOAT(1.5749998092651367), FLOAT(236.35699462890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.609996795654297), FLOAT(-77.39498901367188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7599997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-44.95899963378906), FLOAT(0.20099997520446777), FLOAT(242.94195556640625), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-44.19999694824219), FLOAT(0.20099997520446777), FLOAT(244.62298583984375), FLOAT(220.6719970703125)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-43.05799865722656), FLOAT(0.20099997520446777), FLOAT(241.468994140625), FLOAT(238.40399169921875)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-45.92999267578125), FLOAT(0.20099997520446777), FLOAT(244.907958984375), FLOAT(208.4759521484375)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-43.183990478515625), FLOAT(0.20099997520446777), FLOAT(243.36199951171875), FLOAT(230.14996337890625)])
    CallFunction("chr_set_pos", [INT(8112), FLOAT(-42.03999328613281), FLOAT(0.20099997520446777), FLOAT(243.19500732421875), FLOAT(227.1209716796875)])
    CallFunction("chr_set_display_name", [INT(62992), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(62992), '<#E_6#M_2#B_0>', 'Hmph. Então nos farejaram... Mas isso não significa', INT(10), 'que vamos simplesmente entregar isso!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62991), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(62991), '<#E_6#M_2#B_0>', 'Sejam vocês forasteiros ou a CID—nós não teremos', INT(10), 'misericórdia alguma!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-47.56700134277344), FLOAT(1.182999610900879), FLOAT(239.13494873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.010000228881836), FLOAT(-149.15496826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.977998733520508), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlArmed'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(20), '<#E_6#M_0#B_0><KR>', 'Esses homens parecem profissionais.', INT(10), 'Não peguem leve com eles nem por um segundo!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_display_name", [INT(22), 'Todos'])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0>', 'Certo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(22), ''])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cceb
    set_current_function("QSR201_05_01_END")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSR201_05_01', UNDEF(0x0), 'btl_QSR201_05_01', UNDEF(0x0)],
    )

#Instructions QSR201_05_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSR201_05_01', 'btl_QSR201_05_01', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cd48
    set_current_function("QSR201_05_02_RIFLE_STAND_UP")
    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'chr0765_btl_dead_st', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlWait', UNDEF(0x0)],
    )

#Instructions QSR201_05_02_RIFLE_STAND_UP

    CallFunction("terminate", [INT(65534), INT(2)])
    CallFunction("chr_play_animeclip", [INT(65534), 'chr0765_btl_dead_st', INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(65534), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(65534), FLOAT(-1.0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(65534), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvChr765BtlWait'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ce0e
    set_current_function("QSR201_05_02")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(7147), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-49.15399169921875), UNDEF(0x0), FLOAT(0.6380000114440918), UNDEF(0x0), FLOAT(238.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.24599838256836), UNDEF(0x0), FLOAT(-133.760986328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.940999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'battle/npca0020_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle/npca0020_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0725_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0725', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0725', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0725_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0725', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0725_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), 'chr0725', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), 'chr0725_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), 'chr0725', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar062', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar062', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar023', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar074', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'g00obj02b', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'g00obj02b', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'g00obj02b', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-48.26300048828125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.699951171875), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-47.498992919921875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.80999755859375), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-46.7659912109375), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(241.94000244140625), UNDEF(0x0), FLOAT(231.82598876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-49.38800048828125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.23199462890625), UNDEF(0x0), FLOAT(207.01995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-45.81999206542969), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.0889892578125), UNDEF(0x0), FLOAT(219.4539794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(-44.96598815917969), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.199951171875), UNDEF(0x0), FLOAT(218.376953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-53.06098937988281), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(236.32696533203125), UNDEF(0x0), FLOAT(38.5889892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-51.589996337890625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(240.427978515625), UNDEF(0x0), FLOAT(47.53599548339844), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-54.39898681640625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(236.97900390625), UNDEF(0x0), FLOAT(45.77398681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-48.31599426269531), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(238.3919677734375), UNDEF(0x0), FLOAT(23.197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-49.23699951171875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(236.23895263671875), UNDEF(0x0), FLOAT(14.503997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-50.58299255371094), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(238.3280029296875), UNDEF(0x0), FLOAT(23.18999481201172), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-52.011993408203125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(234.928955078125), UNDEF(0x0), FLOAT(21.87999725341797), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-51.542999267578125), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(250.99298095703125), UNDEF(0x0), FLOAT(178.8079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-50.52899169921875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(250.82000732421875), UNDEF(0x0), FLOAT(170.6739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-58.537994384765625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(239.10595703125), UNDEF(0x0), FLOAT(226.4599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-41.73500061035156), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(234.2869873046875), UNDEF(0x0), FLOAT(358.2059326171875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), FLOAT(-51.589996337890625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(229.57598876953125), UNDEF(0x0), FLOAT(287.281982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), FLOAT(-36.58699035644531), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.4010009765625), UNDEF(0x0), FLOAT(300.2489013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), FLOAT(-25.714996337890625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(260.1959228515625), UNDEF(0x0), FLOAT(236.3299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-45.80699157714844), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(233.4219970703125), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-46.61000061035156), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(230.86700439453125), UNDEF(0x0), FLOAT(355.364990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-49.52398681640625), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(232.06195068359375), UNDEF(0x0), FLOAT(18.152000427246094), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(-46.70500183105469), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(235.50799560546875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(-47.62998962402344), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(232.7559814453125), UNDEF(0x0), FLOAT(100.20098876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0><K>', UNDEF(0x0), "And that's a wrap.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Still, I knew I recognized their style of combat...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'That can wait. Right now, we need to restrain and', UNDEF(0x0), INT(10), UNDEF(0x0), 'interrogate—', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-49.03498840332031), UNDEF(0x0), FLOAT(1.441999912261963), UNDEF(0x0), FLOAT(243.27197265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.645999908447266), UNDEF(0x0), FLOAT(170.678955078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.446000099182129), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(48.79499816894531), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), "...Wait. Don't let your guard down just yet!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(359.7559814453125), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(3.8439998626708984), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(10.195999145507812), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(36.93798828125), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(539), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.864990234375), UNDEF(0x0), FLOAT(1.2849998474121094), UNDEF(0x0), FLOAT(245.470947265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-51.17698669433594), UNDEF(0x0), FLOAT(1.3199996948242188), UNDEF(0x0), FLOAT(243.615966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.230987548828125), UNDEF(0x0), FLOAT(1.0799999237060547), UNDEF(0x0), FLOAT(246.0169677734375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), FLOAT(-41.220001220703125), UNDEF(0x0), FLOAT(0.7579998970031738), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), FLOAT(-51.6619873046875), UNDEF(0x0), FLOAT(1.2009997367858887), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41191), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.842987060546875), UNDEF(0x0), FLOAT(1.3969998359680176), UNDEF(0x0), FLOAT(244.76995849609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.45199966430664), UNDEF(0x0), FLOAT(-148.34295654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.234999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'Reinforcements?!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(40866), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'About time!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-51.53099060058594), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(250.44195556640625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-51.44200134277344), UNDEF(0x0), FLOAT(1.681999683380127), UNDEF(0x0), FLOAT(250.43695068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.571998596191406), UNDEF(0x0), FLOAT(21.659996032714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.303999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), FLOAT(-51.6619873046875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(252.51995849609375), UNDEF(0x0), FLOAT(274.60498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40458), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'Sorry, the procurement took longer than expected!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40458), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "More importantly, we'd better pull back.", UNDEF(0x0), INT(10), UNDEF(0x0), "It'll be trouble if any of us get detained!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.44898986816406), UNDEF(0x0), FLOAT(1.610999584197998), UNDEF(0x0), FLOAT(238.19097900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.652000427246094), UNDEF(0x0), FLOAT(162.41998291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4930000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(1), UNDEF(0x0), 'QSR201_05_02_RIFLE_STAND_UP', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40458), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40458), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40458), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(207.40899658203125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(222.05096435546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(323.1839599609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(318.4010009765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'Man in Black', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40456), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Grgh, it'll mean abandoning some of the parts we've", UNDEF(0x0), INT(10), UNDEF(0x0), "acquired...but there's no way around it!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40456), UNDEF(0x0), FLOAT(-0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'LeftArm_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40455), UNDEF(0x0), FLOAT(-0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'LeftArm_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765Craft03', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.93798828125), UNDEF(0x0), FLOAT(1.5409998893737793), UNDEF(0x0), FLOAT(251.136962890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.107999801635742), UNDEF(0x0), FLOAT(22.419998168945312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8389997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40458), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0250', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40459), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0250', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40458), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40050', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40459), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40050', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.17900085449219), UNDEF(0x0), FLOAT(1.6180000305175781), UNDEF(0x0), FLOAT(242.44500732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.1719970703125), UNDEF(0x0), FLOAT(79.45999145507812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2529997825622559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_6#M_0#B_0>', UNDEF(0x0), "Watch out, everyone! They've got grenades!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41354), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41047), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(-49.1199951171875), UNDEF(0x0), FLOAT(0.2059999704360962), UNDEF(0x0), FLOAT(242.06597900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(-46.17399597167969), UNDEF(0x0), FLOAT(0.20299994945526123), UNDEF(0x0), FLOAT(241.44097900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[I]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E[I]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E[G]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41626), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(-45.87998962402344), UNDEF(0x0), FLOAT(0.20499998331069946), UNDEF(0x0), FLOAT(243.40399169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(-46.94200134277344), UNDEF(0x0), FLOAT(0.20499998331069946), UNDEF(0x0), FLOAT(245.218994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(-49.875), UNDEF(0x0), FLOAT(0.20499998331069946), UNDEF(0x0), FLOAT(245.09295654296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-6.050998687744141), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(171.2030029296875), UNDEF(0x0), FLOAT(179.85699462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-5.769998550415039), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(144.33197021484375), UNDEF(0x0), FLOAT(179.85699462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), FLOAT(-2.734999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(125.1409912109375), UNDEF(0x0), FLOAT(179.85699462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), FLOAT(-6.036998748779297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(161.13397216796875), UNDEF(0x0), FLOAT(179.85699462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[2]#e[H]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[H]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E[H]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E[H]#e[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[2]#e[H]#M_2#B_0>', UNDEF(0x0), "<KR>Only smoke...! But I guess that's its own pain in", UNDEF(0x0), INT(10), UNDEF(0x0), 'the ass...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41626), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.563995361328125), UNDEF(0x0), FLOAT(1.4679999351501465), UNDEF(0x0), FLOAT(241.15997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.45599365234375), UNDEF(0x0), FLOAT(2.0009994506835938), UNDEF(0x0), FLOAT(245.31597900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.30198669433594), UNDEF(0x0), FLOAT(1.7279996871948242), UNDEF(0x0), FLOAT(241.2249755859375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), FLOAT(-5.757999420166016), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-154.76995849609375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), FLOAT(-5.476999282836914), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-181.6409912109375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), FLOAT(-2.4419994354248047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-200.83197021484375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), FLOAT(-5.743999481201172), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-164.8399658203125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2End', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2End', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(40862), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-48.0679931640625), UNDEF(0x0), FLOAT(1.5799999237060547), UNDEF(0x0), FLOAT(243.2919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.660999298095703), UNDEF(0x0), FLOAT(9.604000091552734), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6659998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'They escaped!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "It's not too late. If we give chase now—", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0), FLOAT(275.1849365234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "No, let us take it from here. We've already got a trace", UNDEF(0x0), INT(10), UNDEF(0x0), 'on them, for the most part.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5224), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-44.9739990234375), UNDEF(0x0), FLOAT(1.6929998397827148), UNDEF(0x0), FLOAT(242.23895263671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.312999725341797), UNDEF(0x0), FLOAT(81.12100219726562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0959997177124023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(8112), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-46.94499206542969), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.31396484375), UNDEF(0x0), FLOAT(90.14297485351562), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-46.15399169921875), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(244.0279541015625), UNDEF(0x0), FLOAT(141.45794677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-46.64799499511719), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(241.35400390625), UNDEF(0x0), FLOAT(63.06498718261719), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-47.68598937988281), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(242.84698486328125), UNDEF(0x0), FLOAT(96.98098754882812), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-46.31098937988281), UNDEF(0x0), FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(243.25994873046875), UNDEF(0x0), FLOAT(124.08297729492188), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Compared to other cases, this one isn't so urgent that", UNDEF(0x0), INT(10), UNDEF(0x0), "we can't continue to monitor them until a more", UNDEF(0x0), INT(10), UNDEF(0x0), 'opportune moment arises.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'With that in mind, it would be imprudent of us to', UNDEF(0x0), INT(10), UNDEF(0x0), "involve you 'quasi-diplomats' any further.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8112), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "After all, you've fulfilled your request. There's no", UNDEF(0x0), INT(10), UNDEF(0x0), 'reason not to wash your hands of this affair.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-46.43998718261719), UNDEF(0x0), FLOAT(1.5169997215270996), UNDEF(0x0), FLOAT(242.552001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.552999496459961), UNDEF(0x0), FLOAT(-89.63897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5289993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '(Something tells me this is about more than just', UNDEF(0x0), INT(10), UNDEF(0x0), 'being mindful of our situation...)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "(It's a strangely passive response for the CID...", UNDEF(0x0), INT(10), UNDEF(0x0), "They're not usually one to do things halfway.)", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-44.99699401855469), UNDEF(0x0), FLOAT(1.436999797821045), UNDEF(0x0), FLOAT(242.37396240234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.352999687194824), UNDEF(0x0), FLOAT(139.44097900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9559993743896484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(8112), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E[3]#M[2]#B_0><KR>', UNDEF(0x0), '(The space program is presumably their highest', UNDEF(0x0), INT(10), UNDEF(0x0), 'operational priority at present.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M[2]#B_0><KR>', UNDEF(0x0), '(In that context, the fact someone of his standing', UNDEF(0x0), INT(10), UNDEF(0x0), 'is solitarily in charge of this case speaks to its low', UNDEF(0x0), INT(10), UNDEF(0x0), 'importance.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M[2]#B_0><KR>', UNDEF(0x0), "(But even that doesn't make it any less unnatural,", UNDEF(0x0), INT(10), UNDEF(0x0), 'considering how painstakingly thorough the CID', UNDEF(0x0), INT(10), UNDEF(0x0), 'has been up to this point.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-46.886993408203125), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(241.77197265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.4329986572265625), UNDEF(0x0), FLOAT(-169.7989501953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.556999683380127), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '(Not too happy leaving it at that...but stick our noses', UNDEF(0x0), INT(10), UNDEF(0x0), 'in any further, and they just might get chopped off.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0><K>', UNDEF(0x0), '(Yeah. We might need to call it quits here, given our', UNDEF(0x0), INT(10), UNDEF(0x0), 'position.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0><K>', UNDEF(0x0), "(For now, let's just stick to the request and check all", UNDEF(0x0), INT(10), UNDEF(0x0), 'the goods they bought up.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>With that, Rean and company examined the cargo', UNDEF(0x0), INT(10), UNDEF(0x0), 'left behind by the mysterious group.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>As expected, the orbal microwaves and antenna', UNDEF(0x0), INT(10), UNDEF(0x0), 'components in question were among them.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>At the same time, they also found documentation', UNDEF(0x0), INT(10), UNDEF(0x0), 'that supported their hypothesis.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR201_05_02

    CallFunction("EVENT_BEGIN", [INT(7147)])
    CallFunction("camera_lookat", [FLOAT(-49.15399169921875), FLOAT(0.6380000114440918), FLOAT(238.74798583984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.24599838256836), FLOAT(-133.760986328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.940999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'battle/npca0020_0', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle/npca0020_1', INT(1)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(8112), '', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0725_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0725', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0725', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0725_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0725', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0725_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40457), 'chr0725', '', INT(0)])
    CallFunction("chr_create", [INT(40458), 'chr0725_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40459), 'chr0725', '', INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar062', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar062', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar023', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar074', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'g00obj02b', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'g00obj02b', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'g00obj02b', '', INT(0)])
    CallFunction("chr_create", [INT(40804), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40805), 'g00obj02', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8112), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40457), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40458), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40459), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40804), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40805), INT(0), INT(0)])
    CallFunction("StopMapLoop", [])
    CallFunction("CHR_ERASE", [INT(40458)])
    CallFunction("CHR_ERASE", [INT(40459)])
    CallFunction("CHR_ERASE", [INT(40866)])
    Command("SetAnimation", [INT(40451), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40452), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40453), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40454), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40455), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40456), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40457), INT(3), 'AniAttachEqu0220'])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40457), INT(2), 'AniEvChr765BtlDeadLoop', INT(0)])
    CallFunction("CHR_SETARM", [INT(20), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(22), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(63), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(21), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(169), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8112), INT(3), 'AniAttachEqu0227', FLOAT(0.0)])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvGunBtlWait'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8112), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40451), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(40452), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(40453), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(40454), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(40455), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(40456), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(40457), '#E[3]#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-48.26300048828125), FLOAT(0.20099997520446777), FLOAT(242.699951171875), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-47.498992919921875), FLOAT(0.20099997520446777), FLOAT(244.80999755859375), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-46.7659912109375), FLOAT(0.20099997520446777), FLOAT(241.94000244140625), FLOAT(231.82598876953125)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-49.38800048828125), FLOAT(0.20099997520446777), FLOAT(244.23199462890625), FLOAT(207.01995849609375)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-45.81999206542969), FLOAT(0.20099997520446777), FLOAT(244.0889892578125), FLOAT(219.4539794921875)])
    CallFunction("chr_set_pos", [INT(8112), FLOAT(-44.96598815917969), FLOAT(0.20099997520446777), FLOAT(242.199951171875), FLOAT(218.376953125)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-53.06098937988281), FLOAT(0.20099997520446777), FLOAT(236.32696533203125), FLOAT(38.5889892578125)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-51.589996337890625), FLOAT(0.20099997520446777), FLOAT(240.427978515625), FLOAT(47.53599548339844)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-54.39898681640625), FLOAT(0.20099997520446777), FLOAT(236.97900390625), FLOAT(45.77398681640625)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-48.31599426269531), FLOAT(0.20099997520446777), FLOAT(238.3919677734375), FLOAT(23.197998046875)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-49.23699951171875), FLOAT(0.20099997520446777), FLOAT(236.23895263671875), FLOAT(14.503997802734375)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-50.58299255371094), FLOAT(0.20099997520446777), FLOAT(238.3280029296875), FLOAT(23.18999481201172)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-52.011993408203125), FLOAT(0.20099997520446777), FLOAT(234.928955078125), FLOAT(21.87999725341797)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-51.542999267578125), FLOAT(0.20099997520446777), FLOAT(250.99298095703125), FLOAT(178.8079833984375)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-50.52899169921875), FLOAT(0.20099997520446777), FLOAT(250.82000732421875), FLOAT(170.6739501953125)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(-58.537994384765625), FLOAT(0.20099997520446777), FLOAT(239.10595703125), FLOAT(226.4599609375)])
    CallFunction("chr_set_pos", [INT(40863), FLOAT(-41.73500061035156), FLOAT(0.20099997520446777), FLOAT(234.2869873046875), FLOAT(358.2059326171875)])
    CallFunction("chr_set_pos", [INT(40864), FLOAT(-51.589996337890625), FLOAT(0.20099997520446777), FLOAT(229.57598876953125), FLOAT(287.281982421875)])
    CallFunction("chr_set_pos", [INT(40865), FLOAT(-36.58699035644531), FLOAT(0.20099997520446777), FLOAT(244.4010009765625), FLOAT(300.2489013671875)])
    CallFunction("chr_set_pos", [INT(40866), FLOAT(-25.714996337890625), FLOAT(0.20099997520446777), FLOAT(260.1959228515625), FLOAT(236.3299560546875)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-45.80699157714844), FLOAT(0.20099997520446777), FLOAT(233.4219970703125), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-46.61000061035156), FLOAT(0.20099997520446777), FLOAT(230.86700439453125), FLOAT(355.364990234375)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-49.52398681640625), FLOAT(0.20099997520446777), FLOAT(232.06195068359375), FLOAT(18.152000427246094)])
    CallFunction("chr_set_pos", [INT(40804), FLOAT(-46.70500183105469), FLOAT(0.20099997520446777), FLOAT(235.50799560546875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40805), FLOAT(-47.62998962402344), FLOAT(0.20099997520446777), FLOAT(232.7559814453125), FLOAT(100.20098876953125)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(40451), INT(0)])
    CallFunction("chr_look_chr", [INT(8112), INT(40451), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlDisarmShort'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvGunDisarm'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0><K>', 'E acabamos por aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0><K>', 'Ainda assim, eu sabia que reconhecia o estilo de luta deles...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0><KR>', 'Isso pode esperar. Agora, precisamos contê-los e', INT(10), 'interrogar—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-49.03498840332031), FLOAT(1.441999912261963), FLOAT(243.27197265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.645999908447266), FLOAT(170.678955078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.446000099182129), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(63), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(63), FLOAT(48.79499816894531), FLOAT(230.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(63), '<#L_7#G[3]#M_2#B_0>', '...Espera. Não baixem a guarda ainda!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(20), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(22), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(21), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(169), FLOAT(0.5)])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(20), FLOAT(359.7559814453125), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(22), FLOAT(3.8439998626708984), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(21), FLOAT(10.195999145507812), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(169), FLOAT(36.93798828125), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("SOUND_PLAY_BGM", [INT(539), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("EMO_BIKKURI", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(8112), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(20), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(22), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(21), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(169), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-47.864990234375), FLOAT(1.2849998474121094), FLOAT(245.470947265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-51.17698669433594), FLOAT(1.3199996948242188), FLOAT(243.615966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-48.230987548828125), FLOAT(1.0799999237060547), FLOAT(246.0169677734375), INT(3), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(40866)])
    CallFunction("chr_look_chr", [INT(22), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(8112), INT(40866), FLOAT(0.2999999523162842)])
    CallFunction("chr_curve_reset", [INT(40866)])
    CallFunction("chr_curve_add", [INT(40866), FLOAT(-41.220001220703125), FLOAT(0.7579998970031738), add(FLOAT(248.7669677734375), INT(3))])
    CallFunction("chr_curve_add", [INT(40866), FLOAT(-51.6619873046875), FLOAT(1.2009997367858887), add(FLOAT(247.51995849609375), INT(5))])
    CallFunction("chr_curve_to", [INT(40866), multiply(FLOAT(4.0), FLOAT(3.0)), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40866), INT(0), INT(3)])
    CallFunction("sound_play_se", [INT(40562), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41191), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-47.842987060546875), FLOAT(1.3969998359680176), FLOAT(244.76995849609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.45199966430664), FLOAT(-148.34295654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.234999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(21), '<#E_2#M_0#B_0>', 'Reforços?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(40452), INT(40866), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40510), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_display_name", [INT(40452), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(40452), '<#E_6#M_2#B_0>', 'Já era hora!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_SHOW", [INT(40458)])
    CallFunction("CHR_SHOW", [INT(40459)])
    CallFunction("chr_move_to", [INT(40458), FLOAT(-51.53099060058594), FLOAT(0.20099997520446777), FLOAT(250.44195556640625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40458), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40451), ''])
    CallFunction("camera_lookat", [FLOAT(-51.44200134277344), FLOAT(1.681999683380127), FLOAT(250.43695068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.571998596191406), FLOAT(21.659996032714844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.303999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40866), INT(0)])
    CallFunction("chr_set_pos", [INT(40866), FLOAT(-51.6619873046875), FLOAT(0.20099997520446777), FLOAT(252.51995849609375), FLOAT(274.60498046875)])
    CallFunction("chr_set_display_name", [INT(40458), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(40458), '<#E_0#M_2#B_0>', 'Foi mal, as compras demoraram mais do que o esperado!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40458), '<#E_2#M_2#B_0>', 'Mais importante, é melhor recuarmos.', INT(10), 'Vai dar problema se algum de nós for detido!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40458), ''])
    CallFunction("camera_lookat", [FLOAT(-50.44898986816406), FLOAT(1.610999584197998), FLOAT(238.19097900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.652000427246094), FLOAT(162.41998291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4930000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(40451), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40453), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40454), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40455), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40456), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40457), INT(20), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40455), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    Command("Cmd_system_03", [INT(40452), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40452), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40451), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    Command("Cmd_system_03", [INT(40453), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40454), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    Command("Cmd_system_03", [INT(40456), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40457), INT(1), 'QSR201_05_02_RIFLE_STAND_UP'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(20), INT(40456), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(22), INT(40456), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(21), INT(40458), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(63), INT(40458), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(169), INT(40458), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(8112), INT(40456), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(20), FLOAT(207.40899658203125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(22), FLOAT(222.05096435546875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(63), FLOAT(323.1839599609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(169), FLOAT(318.4010009765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_set_display_name", [INT(40456), 'Homem de Preto'])
    Command("Cmd_text_06", [INT(40456), '<#E_6#M_2#B_0>', 'Grgh, isso significa abandonar algumas das peças que', INT(10), 'conseguimos... mas não tem outro jeito!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40456), ''])
    CallFunction("wait_terminate", [INT(40456), INT(1)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(510), INT(40456), FLOAT(-0.019999995827674866), INT(0), INT(0), INT(40), INT(0), INT(180), INT(1), INT(1), INT(1), FLOAT(0.0), 'LeftArm_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(511), INT(40455), FLOAT(-0.019999995827674866), INT(0), INT(0), INT(40), INT(0), INT(180), INT(1), INT(1), INT(1), FLOAT(0.0), 'LeftArm_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(40457), INT(2), 'AniEvChr765Craft03', INT(-1), FLOAT(1.1999998092651367)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40456), INT(24), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(40455), INT(24), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-50.93798828125), FLOAT(1.5409998893737793), FLOAT(251.136962890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.107999801635742), FLOAT(22.419998168945312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8389997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(40458), INT(3), 'AniAttachEqu0250', INT(0)])
    Command("SetAnimation", [INT(40459), INT(3), 'AniAttachEqu0250', INT(0)])
    Command("SetAnimation", [INT(40458), INT(2), 'AniEv40050', INT(0)])
    Command("SetAnimation", [INT(40459), INT(2), 'AniEv40050', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40458), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40459), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-48.17900085449219), FLOAT(1.6180000305175781), FLOAT(242.44500732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.1719970703125), FLOAT(79.45999145507812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2529997825622559), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(20), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(8112), '#E_6#M_2#B_0'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvKintyo'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvKintyo2'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvKintyo2'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHirumi'])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(20), '<#E_6#M_0#B_0>', 'Cuidado, pessoal! Eles têm granadas!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41354), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41047), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(500), FLOAT(-49.1199951171875), FLOAT(0.2059999704360962), FLOAT(242.06597900390625), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(501), FLOAT(-46.17399597167969), FLOAT(0.20299994945526123), FLOAT(241.44097900390625), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(20), '#E[I]#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E[I]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E[G]#M_2#B_0'])
    CallFunction("chr_face", [INT(8112), '#E[3]#M_2#B_0'])
    CallFunction("sound_play_se", [INT(41626), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(502), FLOAT(-45.87998962402344), FLOAT(0.20499998331069946), FLOAT(243.40399169921875), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(503), FLOAT(-46.94200134277344), FLOAT(0.20499998331069946), FLOAT(245.218994140625), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(504), FLOAT(-49.875), FLOAT(0.20499998331069946), FLOAT(245.09295654296875), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("CHR_ERASE", [INT(40451)])
    CallFunction("CHR_ERASE", [INT(40452)])
    CallFunction("CHR_ERASE", [INT(40453)])
    CallFunction("CHR_ERASE", [INT(40454)])
    CallFunction("CHR_ERASE", [INT(40455)])
    CallFunction("CHR_ERASE", [INT(40456)])
    CallFunction("CHR_ERASE", [INT(40457)])
    CallFunction("CHR_ERASE", [INT(40458)])
    CallFunction("CHR_ERASE", [INT(40459)])
    CallFunction("chr_set_flag", [INT(40862), INT(16)])
    CallFunction("chr_set_flag", [INT(40863), INT(16)])
    CallFunction("chr_set_flag", [INT(40864), INT(16)])
    CallFunction("chr_set_flag", [INT(40866), INT(16)])
    CallFunction("chr_set_pos", [INT(40862), FLOAT(-6.050998687744141), FLOAT(-0.0), FLOAT(171.2030029296875), FLOAT(179.85699462890625)])
    CallFunction("chr_set_pos", [INT(40863), FLOAT(-5.769998550415039), FLOAT(-0.0), FLOAT(144.33197021484375), FLOAT(179.85699462890625)])
    CallFunction("chr_set_pos", [INT(40864), FLOAT(-2.734999656677246), FLOAT(-0.0), FLOAT(125.1409912109375), FLOAT(179.85699462890625)])
    CallFunction("chr_set_pos", [INT(40866), FLOAT(-6.036998748779297), FLOAT(-0.0), FLOAT(161.13397216796875), FLOAT(179.85699462890625)])
    CallFunction("chr_face", [INT(20), '#E[2]#e[H]#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E[H]#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E[H]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(8112), '#E[H]#e[2]#M_0#B_0'])
    Command("Cmd_text_06", [INT(22), '<#E[2]#e[H]#M_2#B_0>', '<KR>Só fumaça...! Mas acho que isso já é um pé no', INT(10), 'saco por si só...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("sound_stop_se", [INT(41626), INT(2)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-47.563995361328125), FLOAT(1.4679999351501465), FLOAT(241.15997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-48.45599365234375), FLOAT(2.0009994506835938), FLOAT(245.31597900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-47.30198669433594), FLOAT(1.7279996871948242), FLOAT(241.2249755859375), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40862), FLOAT(-5.757999420166016), FLOAT(-0.0), FLOAT(-154.76995849609375), multiply(FLOAT(4.0), FLOAT(3.0)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40863), FLOAT(-5.476999282836914), FLOAT(-0.0), FLOAT(-181.6409912109375), multiply(FLOAT(4.0), FLOAT(3.0)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40864), FLOAT(-2.4419994354248047), FLOAT(-0.0), FLOAT(-200.83197021484375), multiply(FLOAT(4.0), FLOAT(3.0)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40866), FLOAT(-5.743999481201172), FLOAT(-0.0), FLOAT(-164.8399658203125), multiply(FLOAT(4.0), FLOAT(3.0)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40862), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40863), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40864), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40866), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40562), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvKintyoEnd'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvKintyo2End'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvKintyoEnd'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvKintyo2End'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHirumiEnd'])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvKintyoEnd'])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8112), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(20), INT(40862), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [INT(22), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(22), INT(40862), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(21), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(21), INT(40862), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(63), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(63), INT(40862), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(169), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(169), INT(40862), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(8112), INT(40862), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(8112), INT(40862), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-48.0679931640625), FLOAT(1.5799999237060547), FLOAT(243.2919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.660999298095703), FLOAT(9.604000091552734), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6659998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_2#B_0>', 'Eles escaparam!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0>', 'Não é tarde demais. Se formos atrás agora—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8112), INT(20), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(8112), FLOAT(275.1849365234375), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0><K>', 'Não, deixe que assumimos daqui. Já conseguimos', INT(10), 'rastreá-los, na maior parte.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(22), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("EMO_PA", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(63), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(63), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("EMO_PA", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(21), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(21), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("EMO_PA", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(169), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(169), INT(8112), FLOAT(0.2999999523162842)])
    CallFunction("EMO_PA", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5224), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(-44.9739990234375), FLOAT(1.6929998397827148), FLOAT(242.23895263671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.312999725341797), FLOAT(81.12100219726562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0959997177124023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40862)])
    CallFunction("CHR_ERASE", [INT(40863)])
    CallFunction("CHR_ERASE", [INT(40864)])
    CallFunction("CHR_ERASE", [INT(40866)])
    CallFunction("chr_stop_turn", [INT(8112)])
    Command("SetAnimation", [INT(8112), INT(2), 'AniEvTekosi'])
    CallFunction("CHR_HEAD_NO", [INT(8112), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-46.94499206542969), FLOAT(0.20099997520446777), FLOAT(242.31396484375), FLOAT(90.14297485351562)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-46.15399169921875), FLOAT(0.20099997520446777), FLOAT(244.0279541015625), FLOAT(141.45794677734375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-46.64799499511719), FLOAT(0.20099997520446777), FLOAT(241.35400390625), FLOAT(63.06498718261719)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-47.68598937988281), FLOAT(0.20099997520446777), FLOAT(242.84698486328125), FLOAT(96.98098754882812)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-46.31098937988281), FLOAT(0.20099997520446777), FLOAT(243.25994873046875), FLOAT(124.08297729492188)])
    Command("Cmd_text_06", [INT(8112), '<#E[3]#M_2#B_0>', 'Comparado a outros casos, este não é tão urgente a ponto', INT(10), 'de não podermos continuar monitorando até que surja', INT(10), 'um momento mais oportuno.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8112), '<#E_2#M_2#B_0>', 'Com isso em mente, seria imprudente da nossa parte', INT(10), "envolver vocês 'quase-diplomatas' ainda mais."])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8112), '<#E_0#M_2#B_0>', 'Afinal, vocês cumpriram seu pedido. Não há razão', INT(10), 'para não lavarem as mãos deste assunto.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-46.43998718261719), FLOAT(1.5169997215270996), FLOAT(242.552001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.552999496459961), FLOAT(-89.63897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5289993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.5)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_0#B_0>', '(Algo me diz que isso é mais do que apenas', INT(10), 'consideração pela nossa situação...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(169), INT(20), FLOAT(0.5)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B_0>', '(É uma resposta estranhamente passiva para a CID...', INT(10), 'Eles geralmente não fazem as coisas pela metade.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-44.99699401855469), FLOAT(1.436999797821045), FLOAT(242.37396240234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.352999687194824), FLOAT(139.44097900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9559993743896484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(21), INT(8112), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(21), '<#E[3]#M[2]#B_0><KR>', '(O programa espacial é presumivelmente a maior', INT(10), 'prioridade operacional deles no momento.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_2#M[2]#B_0><KR>', '(Nesse contexto, o fato de alguém da posição dele estar', INT(10), 'sozinho no comando deste caso mostra sua baixa', INT(10), 'importância.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_8#M[2]#B_0><KR>', '(Mas mesmo isso não torna menos antinatural,', INT(10), 'considerando o quão meticulosa a CID', INT(10), 'tem sido até agora.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-46.886993408203125), FLOAT(1.691999912261963), FLOAT(241.77197265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.4329986572265625), FLOAT(-169.7989501953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.556999683380127), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B_0>', '(Não estou feliz em deixar por isso mesmo... mas se', INT(10), 'metermos o nariz ainda mais, ele pode acabar sendo cortado.)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvUdegumi'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0><K>', '(É. Talvez precisemos encerrar por aqui, dada a nossa', INT(10), 'posição.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0><K>', '(Por enquanto, vamos apenas nos ater ao pedido e verificar', INT(10), 'todas as mercadorias que eles compraram.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Com isso, Rean e companhia examinaram a carga', INT(10), 'deixada para trás pelo grupo misterioso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Como esperado, os micro-ondas orbais e componentes', INT(10), 'de antena em questão estavam entre eles.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Ao mesmo tempo, eles também encontraram documentos', INT(10), 'que apoiavam sua hipótese.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x314dd
    set_current_function("QSR201_05_02_END")
    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR201_05_02_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31501
    set_current_function("QSR212_02_00")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(7322), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.276998519897461), UNDEF(0x0), FLOAT(3.040999412536621), UNDEF(0x0), FLOAT(4.940999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2989999055862427), UNDEF(0x0), FLOAT(0.4859999418258667), UNDEF(0x0), FLOAT(-2.232999801635742), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.19999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh5005', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'veh5002', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), 'chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Test Bike', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), "Crow's Bike", UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), "Emilia's Bike", UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40553), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRunEmilia', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-3.1949996948242188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.2059999704360962), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.072999954223633), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.9930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(4.836999893188477), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.10999998450279236), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.004999998956918716), UNDEF(0x0), FLOAT(0.004999998956918716), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.285999298095703), UNDEF(0x0), FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(3.4600000381469727), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9079999923706055), UNDEF(0x0), FLOAT(1.2659997940063477), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5139999389648438), UNDEF(0x0), FLOAT(153.45599365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4489994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "We're pushing 800 selge an hour.", UNDEF(0x0), INT(10), UNDEF(0x0), "How's it going? Any problems yet?", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), "Nope—far from it. It's been perfectly stable so far.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "There's not much vibration or noise, either.", UNDEF(0x0), INT(10), UNDEF(0x0), 'It makes for a pretty comfortable ride, actually.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Huh... Mind if we switch off?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(5.177999496459961), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.010000228881836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(3.1489992141723633), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.35099983215332), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.004999160766602), UNDEF(0x0), FLOAT(0.9779999256134033), UNDEF(0x0), FLOAT(4.51099967956543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.670999526977539), UNDEF(0x0), FLOAT(1.3029999732971191), UNDEF(0x0), FLOAT(6.102998733520508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.163000106811523), UNDEF(0x0), FLOAT(1.3179998397827148), UNDEF(0x0), FLOAT(4.35999870300293), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "Yep... Doesn't raise a fuss if I up the speed while", UNDEF(0x0), INT(10), UNDEF(0x0), 'driving normally.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Rolls along just as smooth as my own wheels, too...', UNDEF(0x0), INT(10), UNDEF(0x0), 'So what if we try this?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.170000076293945), UNDEF(0x0), FLOAT(1.1069998741149902), UNDEF(0x0), FLOAT(6.942998886108398), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6679999828338623), UNDEF(0x0), FLOAT(-179.89300537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.531000137329102), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[E]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41296), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(5.177999496459961), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(19.26799774169922), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(3.258999824523926), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(15.470996856689453), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(3.258999824523926), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(17.834999084472656), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.232999801635742), UNDEF(0x0), FLOAT(1.3579998016357422), UNDEF(0x0), FLOAT(18.87299346923828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2189998626708984), UNDEF(0x0), FLOAT(-138.89794921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.030999183654785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '1,250 selge per hour now... Any luck?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[332]#M_2#B[7]>', UNDEF(0x0), 'I opened the throttle pretty hard...but still no dice.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[776]#M_2#B_0>', UNDEF(0x0), 'Tch, if only we had a better idea of what it takes to', UNDEF(0x0), INT(10), UNDEF(0x0), 'make this thing go haywire...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(6.644998550415039), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(22.53399658203125), UNDEF(0x0), FLOAT(129.14398193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(7.727998733520508), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(21.423995971679688), UNDEF(0x0), FLOAT(315.1319580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(8.093997955322266), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(23.485000610351562), UNDEF(0x0), FLOAT(73.73898315429688), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(8.299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.561996459960938), UNDEF(0x0), FLOAT(40.62998962402344), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.244998931884766), UNDEF(0x0), FLOAT(3.9319992065429688), UNDEF(0x0), FLOAT(20.56800079345703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.789999008178711), UNDEF(0x0), FLOAT(1.3029999732971191), UNDEF(0x0), FLOAT(10.965999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.314998626708984), UNDEF(0x0), FLOAT(1.6019997596740723), UNDEF(0x0), FLOAT(20.571998596191406), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.073999404907227), UNDEF(0x0), FLOAT(1.4089999198913574), UNDEF(0x0), FLOAT(22.402999877929688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.244998931884766), UNDEF(0x0), FLOAT(-18.3699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.865999221801758), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'What now? Trying to replicate the conditions they', UNDEF(0x0), INT(10), UNDEF(0x0), 'mentioned is getting us nowhere.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<K>Well, unlike us, the folks who demoed these bikes', UNDEF(0x0), INT(10), UNDEF(0x0), "didn't know squat about them acting screwy.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<K>Could be there's some element we're subconsciously", UNDEF(0x0), INT(10), UNDEF(0x0), 'overlooking here.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[E]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E[E]#M_8#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.6139984130859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.41600000858306885), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.8489990234375), UNDEF(0x0), FLOAT(1.1479997634887695), UNDEF(0x0), FLOAT(19.604995727539062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.006999969482422), UNDEF(0x0), FLOAT(1.2709999084472656), UNDEF(0x0), FLOAT(24.380996704101562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.038999557495117), UNDEF(0x0), FLOAT(1.3139996528625488), UNDEF(0x0), FLOAT(19.875999450683594), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.6139984130859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(19.402999877929688), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(199.51995849609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(240.37298583984375), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41320), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRideBikeWaitEmilia', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.028999328613281), UNDEF(0x0), FLOAT(1.1399998664855957), UNDEF(0x0), FLOAT(19.62999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.668998718261719), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(21.17699432373047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.882999420166016), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), FLOAT(19.602996826171875), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(7.33599853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(21.742996215820312), UNDEF(0x0), FLOAT(225.36297607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Heya, Imperial heroes. Short time no see.', UNDEF(0x0), INT(10), UNDEF(0x0), 'You guys checking out the sights?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "Heh... Though I can't say it looks like you're having", UNDEF(0x0), INT(10), UNDEF(0x0), 'much fun.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.644998550415039), UNDEF(0x0), FLOAT(1.2579998970031738), UNDEF(0x0), FLOAT(21.27399444580078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.48699951171875), UNDEF(0x0), FLOAT(38.42399597167969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.432999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'Major Emilia...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Wait—didn't you have to return to base?", UNDEF(0x0), INT(10), UNDEF(0x0), "You're a little off track, if you haven't noticed.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[1111110]#M_A#B_0>', UNDEF(0x0), "<K>Oh, I'm just touring around.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>My schedule's about to be packed solid, so I figured", UNDEF(0x0), INT(10), UNDEF(0x0), "I'd wrap up with a quick run through this route.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[E]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'I see... Well, not to interrupt, but do you think we', UNDEF(0x0), INT(10), UNDEF(0x0), 'could pick your brain for a second?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Rean explained the situation to Major Emilia.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(7.496999740600586), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(22.57799530029297), UNDEF(0x0), FLOAT(175.19000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(8.470996856689453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(22.37799835205078), UNDEF(0x0), FLOAT(225.36297607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), FLOAT(7.520999908447266), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(21.172996520996094), UNDEF(0x0), FLOAT(21.363998413085938), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(8.505996704101562), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(18.602996826171875), UNDEF(0x0), FLOAT(40.42698669433594), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.606998443603516), UNDEF(0x0), FLOAT(1.3279995918273926), UNDEF(0x0), FLOAT(21.45800018310547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.556999206542969), UNDEF(0x0), FLOAT(-157.89495849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1409997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Uh-huh... I get'cha.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "In that case, how's about the three of us have", UNDEF(0x0), INT(10), UNDEF(0x0), 'ourselves a race?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[E]#M_8#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E[E]#M_8#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.099998474121094), UNDEF(0x0), FLOAT(1.3550000190734863), UNDEF(0x0), FLOAT(22.31999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7009992599487305), UNDEF(0x0), FLOAT(47.58299255371094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0859994888305664), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'A...race?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Now there's a good way to push this thing into going", UNDEF(0x0), INT(10), UNDEF(0x0), 'outta whack.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'No better excuse to tear up the pavement and bust', UNDEF(0x0), INT(10), UNDEF(0x0), 'out the stunts.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.606998443603516), UNDEF(0x0), FLOAT(1.3279995918273926), UNDEF(0x0), FLOAT(21.45800018310547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.556999206542969), UNDEF(0x0), FLOAT(-157.89495849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5149993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[1111110]#M_0#B_0>', UNDEF(0x0), 'Exactly. Try to force the issue, and you could be at', UNDEF(0x0), INT(10), UNDEF(0x0), 'it forever.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'But cutting loose with a little competition instead will', UNDEF(0x0), INT(10), UNDEF(0x0), 'let the problem replicate itself naturally.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<K>That does make a certain sort of sense...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.847999572753906), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(22.43799591064453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.465999960899353), UNDEF(0x0), FLOAT(71.30999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.930999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "All right... I'm convinced.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Consider your challenge accepted.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "Heh. Somethin' tells me you just wanna have one last", UNDEF(0x0), INT(10), UNDEF(0x0), 'showdown for the road.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.788999557495117), UNDEF(0x0), FLOAT(1.4159998893737793), UNDEF(0x0), FLOAT(21.332000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.966999053955078), UNDEF(0x0), FLOAT(-155.7049560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.064999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'Aww, am I that obvious? Gimme some credit,', UNDEF(0x0), INT(10), UNDEF(0x0), "though: if there's orbal bike trouble, you can bet I'll", UNDEF(0x0), INT(10), UNDEF(0x0), 'chip in.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'Still, a race is a race—you better take it seriously!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.802000045776367), UNDEF(0x0), FLOAT(1.3469996452331543), UNDEF(0x0), FLOAT(22.031997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.470998764038086), UNDEF(0x0), FLOAT(-16.993995666503906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5769996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Hey, say no more.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaruki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), 'After all the guinea pig work we did for these things', UNDEF(0x0), INT(10), UNDEF(0x0), "back in Erebonia, phoning it in just ain't an option!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[111110]#M_2#B_0>', UNDEF(0x0), "Right. Even if we won out in the end, today's training", UNDEF(0x0), INT(10), UNDEF(0x0), 'exercise taught us the hard way not to underestimate', UNDEF(0x0), INT(10), UNDEF(0x0), 'you.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "So if it's a battle of the bikes you want, Major Emilia,", UNDEF(0x0), INT(10), UNDEF(0x0), "it's a battle you'll get!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR212_02_00

    CallFunction("EVENT_BEGIN", [INT(7322)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.276998519897461), FLOAT(3.040999412536621), FLOAT(4.940999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.2989999055862427), FLOAT(0.4859999418258667), FLOAT(-2.232999801635742), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.19999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(185), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh5005', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'veh5002', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(185), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(185), 'chr5401_c00', INT(0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(185), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_display_name", [INT(40551), 'Moto de Teste'])
    CallFunction("chr_set_display_name", [INT(40552), 'Moto do Crow'])
    CallFunction("chr_set_display_name", [INT(40553), 'Moto da Emilia'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40551), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(185), INT(40553), 'Ride_Point', 'AniEvRideBikeRunEmilia', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniRun'])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-3.1949996948242188), FLOAT(0.0), FLOAT(-0.2059999704360962), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.072999954223633), FLOAT(0.0), FLOAT(1.9930000305175781), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(4.836999893188477), FLOAT(0.0), FLOAT(0.10999998450279236), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(22), INT(-20), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(185)])
    CallFunction("CHR_ERASE", [INT(40553)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_vibrate", [FLOAT(0.004999998956918716), FLOAT(0.004999998956918716), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-6.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("camera_lookat", [FLOAT(6.285999298095703), FLOAT(1.0479998588562012), FLOAT(3.4600000381469727), INT(3), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9079999923706055), FLOAT(1.2659997940063477), FLOAT(1.056999683380127), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.5139999389648438), FLOAT(153.45599365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4489994049072266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B_0>', 'Estamos chegando a 800 selge por hora.', INT(10), 'Como está indo? Algum problema?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(65535), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B[3]>', 'Não—longe disso. Tem estado perfeitamente estável até agora.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'Não tem muita vibração nem barulho, também.', INT(10), 'Na verdade, a pilotagem está bem confortável.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0>', 'Hã... Se importa se trocarmos?'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(20), INT(40551)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(22), INT(40552)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40551), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(5.177999496459961), FLOAT(0.0), FLOAT(4.010000228881836), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(3.1489992141723633), FLOAT(0.0), FLOAT(6.35099983215332), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(22), INT(65535), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.004999160766602), FLOAT(0.9779999256134033), FLOAT(4.51099967956543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.670999526977539), FLOAT(1.3029999732971191), FLOAT(6.102998733520508), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.163000106811523), FLOAT(1.3179998397827148), FLOAT(4.35999870300293), INT(3), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-6.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_look_dir", [INT(22), INT(-20), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_4#B_0>', 'Sim... Não dá problema se eu aumentar a velocidade', INT(10), 'enquanto dirijo normalmente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', 'Roda tão suave quanto a minha própria moto também...', INT(10), 'Então, e se tentarmos isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(40551), INT(30), add(FLOAT(4.0), INT(1)), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), FLOAT(0.5), FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41097), FLOAT(0.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-6.0), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.170000076293945), FLOAT(1.1069998741149902), FLOAT(6.942998886108398), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.6679999828338623), FLOAT(-179.89300537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.531000137329102), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    CallFunction("chr_face", [INT(20), '#E[E]#M[H]#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_move_forward", [INT(40552), INT(20), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), FLOAT(0.5), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(20), INT(65535), FLOAT(0.5)])
    CallFunction("chr_face", [INT(20), '#E_2#M_A#B_0'])
    CallFunction("sound_play_se", [INT(41296), FLOAT(2.0), FLOAT(0.5), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(0.2999999523162842)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(5.177999496459961), FLOAT(0.0), FLOAT(19.26799774169922), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(3.258999824523926), FLOAT(0.0), FLOAT(15.470996856689453), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(20), INT(-10), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(40552), FLOAT(3.258999824523926), FLOAT(0.0), FLOAT(17.834999084472656), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), FLOAT(0.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(4.232999801635742), FLOAT(1.3579998016357422), FLOAT(18.87299346923828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.2189998626708984), FLOAT(-138.89794921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.030999183654785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-50.0), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-5.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.1499996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_wait_move", [INT(40552)])
    CallFunction("chr_look_dir", [INT(20), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0>', '1.250 selge por hora agora... Alguma sorte?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(-20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E[332]#M_2#B[7]>', 'Eu acelerei com vontade... mas ainda nada.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(22), INT(-20), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E[776]#M_2#B_0>', 'Tsc, se ao menos tivéssemos uma ideia melhor do que é', INT(10), 'preciso para fazer essa coisa dar pane...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("StopMapLoop", [])
    CallFunction("map_reset_loop_move", [])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(20), INT(40552)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(22), INT(40551)])
    Command("SetAnimation", [INT(20), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(22), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniWait', INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(6.644998550415039), FLOAT(-0.0), FLOAT(22.53399658203125), FLOAT(129.14398193359375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(7.727998733520508), FLOAT(-0.0), FLOAT(21.423995971679688), FLOAT(315.1319580078125)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(8.093997955322266), FLOAT(0.0), FLOAT(23.485000610351562), FLOAT(73.73898315429688)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(8.299999237060547), FLOAT(0.0), FLOAT(20.561996459960938), FLOAT(40.62998962402344)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvUdegumiLoop'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiLoop'])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(20), INT(0), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(65535), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(65535), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.244998931884766), FLOAT(3.9319992065429688), FLOAT(20.56800079345703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.789999008178711), FLOAT(1.3029999732971191), FLOAT(10.965999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.314998626708984), FLOAT(1.6019997596740723), FLOAT(20.571998596191406), INT(3), INT(2), INT(-1)])
    CallFunction("camera_vibrate", [INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.073999404907227), FLOAT(1.4089999198913574), FLOAT(22.402999877929688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.244998931884766), FLOAT(-18.3699951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.865999221801758), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_2#B_0>', 'E agora? Tentar replicar as condições que eles', INT(10), 'mencionaram não está levando a lugar nenhum.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_0#B_0>', '<K>Bom, ao contrário de nós, o pessoal que testou essas motos', INT(10), 'não sabia bulhufas sobre elas estarem agindo estranho.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B_0>', '<K>Pode ser que haja algum elemento que estamos', INT(10), 'inconscientemente ignorando aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-5.0), FLOAT(1.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41097), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E[E]#M[H]#B_0'])
    CallFunction("chr_face", [INT(22), '#E[E]#M_8#B_0'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("wait", [INT(1)])
    CallFunction("CHR_SHOW", [INT(185)])
    CallFunction("CHR_SHOW", [INT(40553)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(5.6139984130859375), FLOAT(0.0), FLOAT(-0.41600000858306885), FLOAT(0.0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.8489990234375), FLOAT(1.1479997634887695), FLOAT(19.604995727539062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.006999969482422), FLOAT(1.2709999084472656), FLOAT(24.380996704101562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.038999557495117), FLOAT(1.3139996528625488), FLOAT(19.875999450683594), INT(4), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(40553), FLOAT(5.6139984130859375), FLOAT(0.0), FLOAT(19.402999877929688), add(FLOAT(4.0), INT(4)), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(0), INT(1)])
    CallFunction("chr_turn_to", [INT(20), FLOAT(199.51995849609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(22), FLOAT(240.37298583984375), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(22), INT(185), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(185), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41320), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42066), INT(2)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_wait_move", [INT(40553)])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvRideBikeWaitEmilia', INT(1)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniEvRideBikeWait', INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(6.028999328613281), FLOAT(1.1399998664855957), FLOAT(19.62999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.668998718261719), FLOAT(1.4839997291564941), FLOAT(21.17699432373047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.882999420166016), FLOAT(1.3839998245239258), FLOAT(19.602996826171875), INT(2), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(7.33599853515625), FLOAT(0.0), FLOAT(21.742996215820312), FLOAT(225.36297607421875)])
    CallFunction("chr_look_chr", [INT(185), INT(20), FLOAT(0.5)])
    CallFunction("chr_wait_turn", [INT(20)])
    CallFunction("chr_wait_turn", [INT(22)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', 'Olá, heróis imperiais. Quanto tempo, hein?', INT(10), 'Vocês estão curtindo a vista?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_8#M_A#B_0>', 'Heh... Embora eu não possa dizer que parece que vocês', INT(10), 'estão se divertindo muito.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.644998550415039), FLOAT(1.2579998970031738), FLOAT(21.27399444580078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.48699951171875), FLOAT(38.42399597167969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.432999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E_E#M_2#B_0>', 'Major Emilia...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_A#B_0>', 'Espera—você não tinha que voltar para a base?', INT(10), 'Você está um pouco fora do caminho, se não percebeu.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(185), INT(22), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[1111110]#M_A#B_0>', '<K>Ah, só estou dando uma volta.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_8#M_0#B_0>', '<K>Minha agenda vai ficar superlotada, então pensei em', INT(10), 'terminar com uma corrida rápida por esta rota.'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E[E]#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(185), INT(20), INT(1)])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_0#B_0>', 'Entendo... Bom, não querendo interromper, mas será que', INT(10), 'podemos te pedir uma opinião rapidinho?'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(185), INT(40553)])
    Command("SetAnimation", [INT(185), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniWait', INT(-1)])
    CallFunction("chr_look_chr", [INT(185), INT(65535), INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Rean explicou a situação para a Major Emilia.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_pos", [INT(20), FLOAT(7.496999740600586), FLOAT(-0.0), FLOAT(22.57799530029297), FLOAT(175.19000244140625)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(8.470996856689453), FLOAT(-0.0), FLOAT(22.37799835205078), FLOAT(225.36297607421875)])
    CallFunction("chr_set_pos", [INT(185), FLOAT(7.520999908447266), FLOAT(0.0), FLOAT(21.172996520996094), FLOAT(21.363998413085938)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(8.505996704101562), FLOAT(0.0), FLOAT(18.602996826171875), FLOAT(40.42698669433594)])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFLoop'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiLoop'])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(185), '#E[1]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(185), INT(-20), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(7.606998443603516), FLOAT(1.3279995918273926), FLOAT(21.45800018310547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.556999206542969), FLOAT(-157.89495849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1409997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(185), '<#E[3]#M_2#B_0>', 'Aham... Saquei.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(185), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', 'Nesse caso, que tal nós três tirarmos', INT(10), 'um racha?'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E[E]#M_8#B_0'])
    CallFunction("chr_face", [INT(22), '#E[E]#M_8#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(8.099998474121094), FLOAT(1.3550000190734863), FLOAT(22.31999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.7009992599487305), FLOAT(47.58299255371094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0859994888305664), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(20), '<#E_E#M_2#B_0>', 'Uma... corrida?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(22), INT(65535), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(22), INT(-15), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E[1]#M_0#B_0>', 'Aí está um bom jeito de forçar essa coisa a', INT(10), 'sair dos trilhos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(22), INT(185), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', 'Não tem desculpa melhor pra rasgar o asfalto e', INT(10), 'mandar umas manobras.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.606998443603516), FLOAT(1.3279995918273926), FLOAT(21.45800018310547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.556999206542969), FLOAT(-157.89495849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5149993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(185), INT(22), FLOAT(0.5)])
    CallFunction("CHR_HEAD_YES", [INT(185), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(185), '<#E[1111110]#M_0#B_0>', 'Exatamente. Tente forçar a barra, e você pode ficar', INT(10), 'nisso para sempre.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(185), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', 'Mas se soltar com uma pequena competição fará', INT(10), 'o problema se replicar naturalmente.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvSian'])
    CallFunction("chr_look_chr", [INT(20), INT(65535), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_2#B_0>', '<K>Isso até que faz um certo sentido...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.847999572753906), FLOAT(1.4829998016357422), FLOAT(22.43799591064453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.465999960899353), FLOAT(71.30999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.930999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(20), INT(185), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'Certo... Estou convencido.', INT(10), 'Considere seu desafio aceito.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_A#B_0>', 'Heh. Algo me diz que você só quer ter um último', INT(10), 'confronto antes de ir.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.788999557495117), FLOAT(1.4159998893737793), FLOAT(21.332000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.966999053955078), FLOAT(-155.7049560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.064999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvTekosi'])
    CallFunction("chr_look_chr", [INT(185), INT(22), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_8#M_A#B_0>', 'Aww, sou tão óbvia assim? Mas me dê um crédito:', INT(10), 'se tem problema com moto orbal, pode apostar que eu', INT(10), 'vou ajudar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_0#B_0>', 'Ainda assim, uma corrida é uma corrida—é bom vocês levarem a sério!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(7.802000045776367), FLOAT(1.3469996452331543), FLOAT(22.031997680664062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.470998764038086), FLOAT(-16.993995666503906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5769996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_A#B_0>', 'Ei, nem precisa falar.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvYaruki'])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_4#B_0>', 'Depois de todo o trabalho de cobaia que fizemos pra essas coisas', INT(10), 'lá em Erebonia, fazer corpo mole não é uma opção!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(20), INT(185), FLOAT(0.5)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvSianEnd'])
    Command("Cmd_text_06", [INT(20), '<#E[111110]#M_2#B_0>', 'Certo. Mesmo que tenhamos vencido no final, o exercício de', INT(10), 'hoje nos ensinou da pior maneira a não subestimar', INT(10), 'você.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(185), INT(20), FLOAT(1.5)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_A#B_0>', 'Então, se é uma batalha de motos que você quer, Major Emilia,', INT(10), 'é uma batalha que você terá!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34578
    set_current_function("QSR212_02_00_END")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR212_02_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x345c9
    set_current_function("QSR212_03_00")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(7323), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.017000198364258), UNDEF(0x0), FLOAT(1.0749998092651367), UNDEF(0x0), FLOAT(5.361000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1050000190734863), UNDEF(0x0), FLOAT(90.3179931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.423999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh5005', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'veh5002', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), 'chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Test Bike', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), "Crow's Bike", UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), "Emilia's Bike", UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40553), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRunEmilia', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-50.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.130000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.3409996032714844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.6269989013671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.1569995880126953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.868000030517578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.8269996643066406), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.041999816894531), UNDEF(0x0), FLOAT(1.0749998092651367), UNDEF(0x0), FLOAT(4.8339996337890625), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9149999618530273), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(9.734996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.589999198913574), UNDEF(0x0), FLOAT(178.5999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3969993591308594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9149999618530273), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(9.734996795654297), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.370999813079834), UNDEF(0x0), FLOAT(164.56298828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.734999656677246), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.004999998956918716), UNDEF(0x0), FLOAT(0.004999998956918716), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.130000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.2159996032714844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.6269989013671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.9389991760253906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.868000030517578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.611000061035156), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.868000030517578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "All right, now that I'm all warmed up...", UNDEF(0x0), INT(10), UNDEF(0x0), 'Ladies first, gents!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_2#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41296), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.593999862670898), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(3.979999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.168998718261719), UNDEF(0x0), FLOAT(-145.83795166015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2609996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "The fastest chick on two wheels doesn't play around!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), 'Fine—time to show off the custom work I got done', UNDEF(0x0), INT(10), UNDEF(0x0), 'in the free cities!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.312999725341797), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(16.983993530273438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.615999221801758), UNDEF(0x0), FLOAT(1.491999626159668), UNDEF(0x0), FLOAT(18.6719970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6949996948242188), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(16.957000732421875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-70.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.427999496459961), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.682999849319458), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(4.44999885559082), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(12.523998260498047), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.2739992141723633), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(16.74799346923828), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(4.44999885559082), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.656000137329102), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(4.44999885559082), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(13.27499771118164), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[3332]#M_A#B[03]', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(25), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.540999412536621), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.8349997997283936), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.439998626708984), UNDEF(0x0), FLOAT(146.2099609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0269994735717773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[0]#M_A#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.427999496459961), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.9829998016357422), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[E]#M_0#B_0>', UNDEF(0x0), "They sure are fired up... Guess I'd better match them!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_6#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5159997940063477), UNDEF(0x0), FLOAT(1.4869999885559082), UNDEF(0x0), FLOAT(17.082000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5759992599487305), UNDEF(0x0), FLOAT(1.5229997634887695), UNDEF(0x0), FLOAT(18.217994689941406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.684000015258789), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(17.084999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.7239999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.454999923706055), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(4.823999404907227), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.118000030517578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.680999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(16.93999481201172), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.7239999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.980998992919922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[#80s0001112]#M_4#B[#80s7770]>', UNDEF(0x0), 'Well, well. Look at you two locking in.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Okay, then—how do you like this?!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_6#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.753999710083008), UNDEF(0x0), FLOAT(0.878000020980835), UNDEF(0x0), FLOAT(16.016998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9379997253417969), UNDEF(0x0), FLOAT(1.432999610900879), UNDEF(0x0), FLOAT(9.131999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.113999366760254), UNDEF(0x0), FLOAT(1.2179999351501465), UNDEF(0x0), FLOAT(16.154998779296875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.7239999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.980998992919922), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41350), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41350), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1409997940063477), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(10.955997467041016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8769998550415039), UNDEF(0x0), FLOAT(141.88299560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7779998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.7239999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.980998992919922), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(4.823999404907227), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.077999114990234), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Ggh, she's a professional, all right!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[333333333332]#M_A#B_0>', UNDEF(0x0), "Don't throw in the towel just yet!", UNDEF(0x0), INT(10), UNDEF(0x0), 'We got a rep to uphold here!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_6#M_6#B[7]>', UNDEF(0x0), 'Catch her on the bend up ahead, Rean!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[33333332]#M_2#B_0>', UNDEF(0x0), 'On it...!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "We won't push this bike to its breaking point anytime", UNDEF(0x0), INT(10), UNDEF(0x0), 'soon unless I ride to win!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_2#M_A#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.3979997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.449996948242188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.105998992919922), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.59499740600586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.680999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(15.37399673461914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-90.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8969993591308594), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(15.613998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7529993057250977), UNDEF(0x0), FLOAT(1.5439996719360352), UNDEF(0x0), FLOAT(17.179000854492188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.74899959564209), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(15.606998443603516), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[#50s11110]#M_A#B[#50s330]>', UNDEF(0x0), "Heh. Shoulda known you'd keep up!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.091999053955078), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(10.697998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.439999580383301), UNDEF(0x0), FLOAT(-141.67498779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7179999351501465), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[C]#M_2#B_0>', UNDEF(0x0), 'Tch, still a hair behind...!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5099992752075195), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(9.518997192382812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4790000915527344), UNDEF(0x0), FLOAT(1.5899996757507324), UNDEF(0x0), FLOAT(11.180000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5099992752075195), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(9.518997192382812), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.3979997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.449996948242188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[3]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3332]#M[0]#B_0>', UNDEF(0x0), "(Major Emilia's skills are on a whole other level—that", UNDEF(0x0), INT(10), UNDEF(0x0), 'much is obvious. But the same could be said for her', UNDEF(0x0), INT(10), UNDEF(0x0), "bike's performance, too...)", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M[2]#B_0>', UNDEF(0x0), "(Speed is her style, so odds are it's customized for", UNDEF(0x0), INT(10), UNDEF(0x0), 'acceleration.)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), '(Which means my best shot of beating her is to—)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "I'm pulling ahead!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.930999755859375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(15.638999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.375), UNDEF(0x0), FLOAT(1.556999683380127), UNDEF(0x0), FLOAT(16.930999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.684999465942383), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(15.75), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[#50s11E]#M[#50sAAH]#B[#50s007]', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[111116]#M_A#B[770]>', UNDEF(0x0), 'Heh. Trying to outsprint me, huh? You got guts!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.727999687194824), UNDEF(0x0), FLOAT(1.2789998054504395), UNDEF(0x0), FLOAT(36.097991943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3459997177124023), UNDEF(0x0), FLOAT(1.3129997253417969), UNDEF(0x0), FLOAT(37.80299377441406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9539995193481445), UNDEF(0x0), FLOAT(1.2789998054504395), UNDEF(0x0), FLOAT(36.16400146484375), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-110.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.6309995651245117), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(35.13999938964844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.680999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(26.412994384765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41193), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(20), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[E]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7309999465942383), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(35.217987060546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.631999969482422), UNDEF(0x0), FLOAT(167.19195556640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6469998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.680999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(52.78498840332031), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), 'Where did that burst of speed come from...?', UNDEF(0x0), INT(10), UNDEF(0x0), "It couldn't have been just a turbocharger!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42116), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6379995346069336), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(52.852996826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2769994735717773), UNDEF(0x0), FLOAT(171.6719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2009997367858887), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-140.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-60), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(-60), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[11112]#M_A#B[0007]>', UNDEF(0x0), 'Oh, just a little space engineering I brought into play.', UNDEF(0x0), INT(10), UNDEF(0x0), "Not that there's anyone else who can handle it.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42116), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[#50s3333332]#M[2]#B_0>', UNDEF(0x0), '(She has the edge when it comes to sprinting.', UNDEF(0x0), INT(10), UNDEF(0x0), 'So instead...!)', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4600000381469727), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(15.819999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0279998779296875), UNDEF(0x0), FLOAT(1.5219998359680176), UNDEF(0x0), FLOAT(17.069000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.613999366760254), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(15.757999420166016), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.3979997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.255996704101562), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.3979997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.871997833251953), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[#50s11E]#M_2#B[#50s007]', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_A#B[7]>', UNDEF(0x0), 'Playing it safe, eh? You do that while I widen', UNDEF(0x0), INT(10), UNDEF(0x0), 'my lead!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[336]#M_4#B[770]', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41193), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41193), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4119997024536133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(13.993000030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.065000057220459), UNDEF(0x0), FLOAT(-140.71197509765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3029999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.3979997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.871997833251953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Her turbocharger may be impressive, but there'll be", UNDEF(0x0), INT(10), UNDEF(0x0), "an opening once she's finished accelerating...!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.7609996795654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(17.76099395751953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.105998992919922), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.890998840332031), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.680999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(26.12799835205078), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6919994354248047), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(26.159996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.606999397277832), UNDEF(0x0), FLOAT(1.5139999389648438), UNDEF(0x0), FLOAT(27.779998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.552000045776367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(26.157997131347656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.7609996795654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(23.77399444580078), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[332]#M_4#B[007]>', UNDEF(0x0), 'You caught up!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[332]#M_2#B[003]>', UNDEF(0x0), "Not just that—I'm blowing straight past you!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41097), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3889999389648438), UNDEF(0x0), FLOAT(0.7919998168945312), UNDEF(0x0), FLOAT(27.73999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.989999771118164), UNDEF(0x0), FLOAT(0.6489999294281006), UNDEF(0x0), FLOAT(34.218994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.589999198913574), UNDEF(0x0), FLOAT(1.0279998779296875), UNDEF(0x0), FLOAT(27.98999786376953), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.4659996032714844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(24.782997131347656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41350), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.63700008392334), UNDEF(0x0), FLOAT(1.3299999237060547), UNDEF(0x0), FLOAT(40.386993408203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.8489990234375), UNDEF(0x0), FLOAT(150.43597412109375), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6309995651245117), UNDEF(0x0), FLOAT(1.315000057220459), UNDEF(0x0), FLOAT(40.381988525390625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.8489990234375), UNDEF(0x0), FLOAT(145.43499755859375), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.4659996032714844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.18699645996094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[6]#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41296), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41350), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41350), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.8949995040893555), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(33.071990966796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(2.618999481201172), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(24.833999633789062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(4.476999282836914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(27.902000427246094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-60.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0749998092651367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(32.06599426269531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4119997024536133), UNDEF(0x0), FLOAT(165.32196044921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4679994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.8949995040893555), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(32.10699462890625), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[332]#M_A#B[03]>', UNDEF(0x0), "There's no way you can use a boost that powerful", UNDEF(0x0), INT(10), UNDEF(0x0), 'back to back...!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-15), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), 'Tch, nicely played...!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_K#M_0#B_0>', UNDEF(0x0), 'Lemme guess: you goaded me into going full throttle', UNDEF(0x0), INT(10), UNDEF(0x0), 'just before we got to the bend?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.63700008392334), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(24.954994201660156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6640000343322754), UNDEF(0x0), FLOAT(-156.29400634765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4600000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'Heh. That way, the timing would line right up with', UNDEF(0x0), INT(10), UNDEF(0x0), "her turbocharger's cooldown period.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Talk about thinking ahead of the curve...', UNDEF(0x0), INT(10), UNDEF(0x0), 'Gotta give you props, Rean!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR212_03_00

    CallFunction("EVENT_BEGIN", [INT(7323)])
    CallFunction("camera_lookat", [FLOAT(4.017000198364258), FLOAT(1.0749998092651367), FLOAT(5.361000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1050000190734863), FLOAT(90.3179931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.423999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(185), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh5005', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'veh5002', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(185), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(185), 'chr5401_c00', INT(0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(185), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_display_name", [INT(40551), 'Moto de Teste'])
    CallFunction("chr_set_display_name", [INT(40552), 'Moto do Crow'])
    CallFunction("chr_set_display_name", [INT(40553), 'Moto da Emilia'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40551), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(185), INT(40553), 'Ride_Point', 'AniEvRideBikeRunEmilia', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniRun'])
    CallFunction("map_start_loop_move", [FLOAT(-50.0), FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.130000114440918), FLOAT(0.0), FLOAT(3.3409996032714844), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.6269989013671875), FLOAT(0.0), FLOAT(3.1569995880126953), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.868000030517578), FLOAT(0.0), FLOAT(3.8269996643066406), FLOAT(0.0)])
    CallFunction("DOF_ON", [INT(5), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(4.041999816894531), FLOAT(1.0749998092651367), FLOAT(4.8339996337890625), INT(4), INT(0), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.009999997913837433), FLOAT(0.009999997913837433), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("chr_move_forward", [INT(40551), INT(10), FLOAT(0.09999999403953552), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(40552), INT(10), FLOAT(0.19999998807907104), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(40553), INT(10), FLOAT(0.25), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-5.0), FLOAT(0.5), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-5.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9149999618530273), subtract(FLOAT(1.4549999237060547), FLOAT(0.07999998331069946)), FLOAT(9.734996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.589999198913574), FLOAT(178.5999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3969993591308594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9149999618530273), subtract(FLOAT(1.4549999237060547), FLOAT(0.07999998331069946)), FLOAT(9.734996795654297), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.370999813079834), FLOAT(164.56298828125), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.734999656677246), INT(4), INT(3), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.004999998956918716), FLOAT(0.004999998956918716), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.130000114440918), FLOAT(0.0), FLOAT(1.2159996032714844), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.6269989013671875), FLOAT(0.0), FLOAT(3.9389991760253906), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.868000030517578), FLOAT(0.0), FLOAT(5.611000061035156), FLOAT(0.0)])
    CallFunction("chr_move_to", [INT(40553), FLOAT(3.868000030517578), FLOAT(0.0), FLOAT(9.5), FLOAT(2.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(0), INT(3)])
    CallFunction("chr_wait_move", [INT(40553)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', 'Muito bem, agora que estou aquecida...', INT(10), 'Damas primeiro, rapazes!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEv55285'])
    CallFunction("chr_face", [INT(185), '#E_2#M_4#B_0'])
    CallFunction("chr_move_forward", [INT(40553), INT(10), FLOAT(1.1999998092651367), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41296), FLOAT(0.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40580), FLOAT(0.5)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(5.593999862670898), subtract(FLOAT(1.5309996604919434), FLOAT(0.07999998331069946)), FLOAT(3.979999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.168998718261719), FLOAT(-145.83795166015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2609996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_move_forward", [INT(40551), INT(-5), FLOAT(0.09999999403953552), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-10.0), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_A#B_0>', 'A garota mais rápida em duas rodas não brinca em serviço!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_6#M_4#B_0>', 'Beleza—hora de mostrar a personalização que fiz', INT(10), 'nas cidades livres!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEv55285'])
    CallFunction("chr_move_forward", [INT(40552), INT(10), FLOAT(1.1999998092651367), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41097), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(1.5)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.312999725341797), subtract(FLOAT(1.4739999771118164), FLOAT(0.07999998331069946)), FLOAT(16.983993530273438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.615999221801758), FLOAT(1.491999626159668), FLOAT(18.6719970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.6949996948242188), subtract(FLOAT(1.4739999771118164), FLOAT(0.07999998331069946)), FLOAT(16.957000732421875), INT(3), INT(3), INT(-1)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-70.0), FLOAT(0.5)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.427999496459961), FLOAT(-0.0), FLOAT(-0.682999849319458), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(4.44999885559082), FLOAT(-0.0), FLOAT(12.523998260498047), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.2739992141723633), FLOAT(-0.0), FLOAT(16.74799346923828), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(4.44999885559082), FLOAT(-0.0), FLOAT(7.656000137329102), FLOAT(0.0)])
    CallFunction("chr_move_to", [INT(40552), FLOAT(4.44999885559082), FLOAT(-0.0), FLOAT(13.27499771118164), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(0), INT(3)])
    CallFunction("chr_move_forward", [INT(40551), INT(-5), FLOAT(0.09999999403953552), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    CallFunction("sound_stop_se", [INT(40580), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-4.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.1499996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(185), '#E[3332]#M_A#B[03]'])
    CallFunction("chr_look_dir", [INT(185), INT(-10), INT(25), INT(1)])
    CallFunction("chr_face", [INT(20), '#E_2#M_A#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_A#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-15.0), FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.540999412536621), subtract(FLOAT(1.5039997100830078), FLOAT(0.07999998331069946)), FLOAT(-0.8349997997283936), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.439998626708984), FLOAT(146.2099609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0269994735717773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_face", [INT(185), '#E[0]#M_A#B[7]'])
    CallFunction("chr_look_dir", [INT(185), INT(-5), INT(-20), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.427999496459961), FLOAT(0.0), FLOAT(-0.9829998016357422), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[E]#M_0#B_0>', 'Eles estão mesmo empolgados... Acho melhor eu acompanhá-los!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55285'])
    CallFunction("chr_move_forward", [INT(40551), INT(10), FLOAT(1.1999998092651367), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(1), INT(0)])
    CallFunction("chr_face", [INT(20), '#E_6#M_A#B_0'])
    CallFunction("sound_play_se", [INT(41097), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40580), FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(1.5)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-4.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.1499996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.5159997940063477), FLOAT(1.4869999885559082), FLOAT(17.082000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.5759992599487305), FLOAT(1.5229997634887695), FLOAT(18.217994689941406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.684000015258789), FLOAT(1.4019999504089355), FLOAT(17.084999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.7239999771118164), FLOAT(0.0), FLOAT(6.454999923706055), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(4.823999404907227), FLOAT(0.0), FLOAT(12.118000030517578), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.680999755859375), FLOAT(0.0), FLOAT(16.93999481201172), FLOAT(0.0)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(2.7239999771118164), FLOAT(0.0), FLOAT(10.980998992919922), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), INT(1)])
    Command("Cmd_text_06", [INT(185), '<#E[#80s0001112]#M_4#B[#80s7770]>', 'Ora, ora. Olha só vocês dois focados.', INT(10), 'Ok, então—o que acham disso?!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEv55285'])
    CallFunction("chr_move_forward", [INT(40553), INT(20), FLOAT(1.5), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(1), INT(0)])
    CallFunction("chr_face", [INT(185), '#E_6#M_4#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.753999710083008), FLOAT(0.878000020980835), FLOAT(16.016998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.9379997253417969), FLOAT(1.432999610900879), FLOAT(9.131999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(5), INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.113999366760254), FLOAT(1.2179999351501465), FLOAT(16.154998779296875), INT(3), INT(0), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-8.0), INT(2)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.7239999771118164), FLOAT(0.0), FLOAT(10.980998992919922), FLOAT(0.0)])
    CallFunction("chr_face", [INT(185), '#E_0#M_0#B_0'])
    CallFunction("sound_play_se", [INT(41350), FLOAT(0.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(41350), INT(1)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-4.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.1409997940063477), subtract(FLOAT(1.4600000381469727), FLOAT(0.07999998331069946)), FLOAT(10.955997467041016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8769998550415039), FLOAT(141.88299560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7779998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.7239999771118164), FLOAT(0.0), FLOAT(10.980998992919922), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(4.823999404907227), FLOAT(0.0), FLOAT(9.077999114990234), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_2#B_0>', 'Ggh, ela é uma profissional, sem dúvida!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(22), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(22), '<#E[333333333332]#M_A#B_0>', 'Não jogue a toalha ainda!', INT(10), 'Temos uma reputação a manter aqui!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(-30), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_6#M_6#B[7]>', 'Alcance ela na curva logo à frente, Rean!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(0), INT(1)])
    CallFunction("chr_face", [INT(22), '#E_2#M_A#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(20), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E[33333332]#M_2#B_0>', 'Deixa comigo...!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(20), INT(-10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_6#M_2#B_0>', 'Não vamos levar essa moto ao limite tão cedo', INT(10), 'a menos que eu corra pra ganhar!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(0.7999999523162842)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_face", [INT(20), '#E_2#M_A#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_A#B_0'])
    CallFunction("chr_face", [INT(185), '#E_2#M_A#B[3]'])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(25), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.3979997634887695), FLOAT(0.0), FLOAT(9.449996948242188), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.105998992919922), FLOAT(0.0), FLOAT(10.59499740600586), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.680999755859375), FLOAT(0.0), FLOAT(15.37399673461914), FLOAT(0.0)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-90.0), FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.8969993591308594), subtract(FLOAT(1.4509997367858887), FLOAT(0.07999998331069946)), FLOAT(15.613998413085938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.7529993057250977), FLOAT(1.5439996719360352), FLOAT(17.179000854492188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.74899959564209), subtract(FLOAT(1.4600000381469727), FLOAT(0.07999998331069946)), FLOAT(15.606998443603516), INT(3), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0999999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[#50s11110]#M_A#B[#50s330]>', 'Heh. Devia saber que você acompanharia!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.091999053955078), subtract(FLOAT(1.5349998474121094), FLOAT(0.07999998331069946)), FLOAT(10.697998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.439999580383301), FLOAT(-141.67498779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7179999351501465), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(1), INT(0)])
    CallFunction("chr_move_forward", [INT(40551), INT(-5), FLOAT(0.09999999403953552), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(22), '<#E[C]#M_2#B_0>', 'Tsc, ainda um pouco atrás...!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.5099992752075195), subtract(FLOAT(1.3550000190734863), FLOAT(0.07999998331069946)), FLOAT(9.518997192382812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.4790000915527344), FLOAT(1.5899996757507324), FLOAT(11.180000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.5099992752075195), subtract(FLOAT(1.5209999084472656), FLOAT(0.07999998331069946)), FLOAT(9.518997192382812), INT(3), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.3979997634887695), FLOAT(0.0), FLOAT(9.449996948242188), FLOAT(0.0)])
    CallFunction("chr_face", [INT(20), '#E[3]#M_A#B_0'])
    CallFunction("chr_look_dir", [INT(20), INT(-10), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), INT(1)])
    Command("Cmd_text_06", [INT(20), '<#E[3332]#M[0]#B_0>', '(As habilidades da Major Emilia estão em outro nível—isso', INT(10), 'é óbvio. Mas o mesmo pode ser dito do desempenho da', INT(10), 'moto dela também...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(20), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M[2]#B_0>', '(Velocidade é o estilo dela, então é provável que seja personalizada para', INT(10), 'aceleração.)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M[2]#B_0>', '(O que significa que minha melhor chance de vencê-la é—)'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-10.0), FLOAT(0.2999999523162842)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSR212_03_00_SELECT_00", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-3.0), FLOAT(0.5)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_52", equal(LoadResult(0), INT(0)))
    Command("Cmd_text_06", [INT(20), '<#E_6#M_6#B_0>', 'Estou passando à frente!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55285'])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.930999755859375), subtract(FLOAT(1.4759998321533203), FLOAT(0.07999998331069946)), FLOAT(15.638999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.375), FLOAT(1.556999683380127), FLOAT(16.930999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.684999465942383), subtract(FLOAT(1.4759998321533203), FLOAT(0.07999998331069946)), FLOAT(15.75), INT(3), INT(3), INT(-1)])
    CallFunction("chr_move_forward", [INT(40551), INT(20), FLOAT(2.5), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), FLOAT(0.5), INT(0)])
    CallFunction("sound_play_se", [INT(41097), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(185), INT(-5), INT(-20), INT(1)])
    CallFunction("chr_face", [INT(185), '#E[#50s11E]#M[#50sAAH]#B[#50s007]'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[111116]#M_A#B[770]>', 'Heh. Tentando me vencer na arrancada, hein? Você tem coragem!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEv55285'])
    CallFunction("chr_move_forward", [INT(40553), INT(20), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), FLOAT(0.5), INT(0)])
    CallFunction("sound_play_se", [INT(41097), FLOAT(-2.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(2.727999687194824), FLOAT(1.2789998054504395), FLOAT(36.097991943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.3459997177124023), FLOAT(1.3129997253417969), FLOAT(37.80299377441406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.9539995193481445), FLOAT(1.2789998054504395), FLOAT(36.16400146484375), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-110.0), FLOAT(0.5)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.6309995651245117), FLOAT(0.0), FLOAT(35.13999938964844), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.680999755859375), FLOAT(0.0), FLOAT(26.412994384765625), FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(41193), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(40553), INT(20), INT(4), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_face", [INT(20), '#E[E]#M[H]#B_0'])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(20), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.7309999465942383), subtract(FLOAT(1.5309996604919434), FLOAT(0.07999998331069946)), FLOAT(35.217987060546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.631999969482422), FLOAT(167.19195556640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6469998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.680999755859375), FLOAT(0.0), FLOAT(52.78498840332031), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[E]#M_2#B_0>', 'De onde veio essa explosão de velocidade...?', INT(10), 'Não pode ter sido apenas um turbo!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-8.0), FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(42116), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.6379995346069336), subtract(FLOAT(1.4779996871948242), FLOAT(0.07999998331069946)), FLOAT(52.852996826171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.2769994735717773), FLOAT(171.6719970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2009997367858887), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-140.0), FLOAT(0.5)])
    CallFunction("chr_move_forward", [INT(40551), INT(-60), INT(2), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    CallFunction("chr_move_forward", [INT(40552), INT(-60), INT(2), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(185), '<#E[11112]#M_A#B[0007]>', 'Ah, só uma engenharia espacialzinha que coloquei em jogo.', INT(10), 'Não que haja mais alguém que consiga lidar com isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42116), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    JUMP('Loc_53')

    Label("Loc_52")

    Command("Cmd_text_06", [INT(20), '<#E[#50s3333332]#M[2]#B_0>', '(Ela tem a vantagem quando se trata de arrancada.', INT(10), 'Então, em vez disso...!)'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.4600000381469727), subtract(FLOAT(1.4499998092651367), FLOAT(0.07999998331069946)), FLOAT(15.819999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.0279998779296875), FLOAT(1.5219998359680176), FLOAT(17.069000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(15), INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.613999366760254), subtract(FLOAT(1.4670000076293945), FLOAT(0.07999998331069946)), FLOAT(15.757999420166016), INT(3), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.3979997634887695), FLOAT(0.0), FLOAT(12.255996704101562), FLOAT(0.0)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(2.3979997634887695), FLOAT(0.0), FLOAT(13.871997833251953), FLOAT(0.1499999761581421), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(185), INT(-5), INT(-20), INT(1)])
    CallFunction("chr_face", [INT(185), '#E[#50s11E]#M_2#B[#50s007]'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_A#B[7]>', 'Jogando seguro, é? Faça isso enquanto eu aumento', INT(10), 'minha liderança!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEv55285'])
    CallFunction("chr_move_forward", [INT(40553), INT(20), FLOAT(1.5), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(1), INT(0)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), INT(1)])
    CallFunction("chr_face", [INT(185), '#E[336]#M_4#B[770]'])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(5), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41193), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(41193), FLOAT(1.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.4119997024536133), subtract(FLOAT(1.554999828338623), FLOAT(0.07999998331069946)), FLOAT(13.993000030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.065000057220459), FLOAT(-140.71197509765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3029999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.3979997634887695), FLOAT(0.0), FLOAT(13.871997833251953), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_2#B_0>', 'O turbo dela pode ser impressionante, mas haverá', INT(10), 'uma abertura assim que ela terminar de acelerar...!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-5.0), FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.7609996795654297), FLOAT(0.0), FLOAT(17.76099395751953), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.105998992919922), FLOAT(0.0), FLOAT(4.890998840332031), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.680999755859375), FLOAT(0.0), FLOAT(26.12799835205078), FLOAT(0.0)])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(185), '#E_2#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.6919994354248047), subtract(FLOAT(1.4489998817443848), FLOAT(0.07999998331069946)), FLOAT(26.159996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.606999397277832), FLOAT(1.5139999389648438), FLOAT(27.779998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.552000045776367), subtract(FLOAT(1.440000057220459), FLOAT(0.07999998331069946)), FLOAT(26.157997131347656), INT(4), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(2.7609996795654297), FLOAT(0.0), FLOAT(23.77399444580078), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(3)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_dir", [INT(185), INT(-5), INT(-20), FLOAT(1.5)])
    Command("Cmd_text_06", [INT(185), '<#E[332]#M_4#B[007]>', 'Você alcançou!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E[332]#M_2#B[003]>', 'Não só isso—estou passando direto por você!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55285'])
    CallFunction("sound_play_se", [INT(41097), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.3889999389648438), FLOAT(0.7919998168945312), FLOAT(27.73999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.989999771118164), FLOAT(0.6489999294281006), FLOAT(34.218994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.589999198913574), FLOAT(1.0279998779296875), FLOAT(27.98999786376953), INT(3), INT(0), INT(-1)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.4659996032714844), FLOAT(0.0), FLOAT(24.782997131347656), FLOAT(0.0)])
    CallFunction("chr_move_forward", [INT(40551), INT(20), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(1), INT(0)])
    CallFunction("chr_face", [INT(185), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_6#M_2#B_0'])
    CallFunction("sound_play_se", [INT(41350), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.63700008392334), FLOAT(1.3299999237060547), FLOAT(40.386993408203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.8489990234375), FLOAT(150.43597412109375), FLOAT(10.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.6309995651245117), FLOAT(1.315000057220459), FLOAT(40.381988525390625), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.8489990234375), FLOAT(145.43499755859375), FLOAT(20.0), INT(3), INT(0), INT(-1)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.4659996032714844), FLOAT(0.0), FLOAT(40.18699645996094), FLOAT(0.0)])
    CallFunction("chr_face", [INT(20), '#E[6]#M[F]#B_0'])
    CallFunction("chr_look_roll", [INT(20), FLOAT(-10.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41296), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41350), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_stop_se", [INT(41350), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.8949995040893555), FLOAT(0.0), FLOAT(33.071990966796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(2.618999481201172), FLOAT(0.0), FLOAT(24.833999633789062), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(4.476999282836914), FLOAT(0.0), FLOAT(27.902000427246094), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), INT(0)])
    CallFunction("chr_look_roll", [INT(20), FLOAT(0.0), FLOAT(0.09999999403953552)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-60.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(20), '#E_2#M_A#B_0'])
    CallFunction("camera_lookat", [FLOAT(3.0749998092651367), subtract(FLOAT(1.4549999237060547), FLOAT(0.07999998331069946)), FLOAT(32.06599426269531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.4119997024536133), FLOAT(165.32196044921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4679994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(2.8949995040893555), FLOAT(0.0), FLOAT(32.10699462890625), FLOAT(0.19999998807907104), INT(0), INT(64)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0999999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(20), '<#E[332]#M_A#B[03]>', 'Não tem como você usar um impulso tão potente', INT(10), 'logo em seguida...!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(-15), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_8#M_4#B_0>', 'Tsc, bem jogado...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_K#M_0#B_0>', 'Deixa eu adivinhar: você me provocou pra acelerar tudo', INT(10), 'bem antes da gente chegar na curva?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(2.63700008392334), subtract(FLOAT(1.4549999237060547), FLOAT(0.07999998331069946)), FLOAT(24.954994201660156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6640000343322754), FLOAT(-156.29400634765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4600000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_A#B_0>', 'Heh. Desse jeito, o timing bateria certinho com', INT(10), 'o período de resfriamento do turbo dela.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_A#B_0>', 'Falando em pensar à frente...', INT(10), 'Tenho que te dar os créditos, Rean!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])

    Label("Loc_53")

    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x388ad
    set_current_function("QSR212_03_00_END")
    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(34588), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR212_03_00_END

    CallFunction("QSR212_03_00_SELECT_00", [])
    CallFunction("flag", [INT(34588)])
    JumpWhenFalse("Loc_54", LoadResult(0))
    CallFunction("QuestAddSP", [INT(17), INT(2)])

    Label("Loc_54")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x38944
    set_current_function("QSR212_03_00_SELECT_00")
    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Accelerate and Pass in One Go', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Maintain the Same Speed as Her', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(34588), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Accelerate and Pass in One Go', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Maintain the Same Speed as Her', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(34588), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QSR212_03_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_55", equal(LoadResult(0), INT(-1)))
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Acelerar e Ultrapassar de Uma Vez', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Manter a Mesma Velocidade que Ela', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(0), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("set_flag", [INT(34588)])

    Label("Loc_56")

    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    POP(4)

    Label("Loc_55")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x38a7f
    set_current_function("QSR212_04_00")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(7324), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.721999168395996), UNDEF(0x0), FLOAT(1.3940000534057617), UNDEF(0x0), FLOAT(7.3339996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.4010000228881836), UNDEF(0x0), FLOAT(129.60595703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6419997215270996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh5005', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'veh5002', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), 'chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Test Bike', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), "Crow's Bike", UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), "Emilia's Bike", UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40553), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRunEmilia', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-70.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.7639999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.013999938964844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.6269989013671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.7919998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(2.258999824523926), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.714999198913574), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.004999998956918716), UNDEF(0x0), FLOAT(0.004999998956918716), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), 'Okay... Time to really step on it!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40583), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.004999998956918716), UNDEF(0x0), FLOAT(0.004999998956918716), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[E]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8859996795654297), UNDEF(0x0), FLOAT(0.809999942779541), UNDEF(0x0), FLOAT(7.258998870849609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.050998687744141), UNDEF(0x0), FLOAT(0.7359998226165771), UNDEF(0x0), FLOAT(11.994998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.396999359130859), UNDEF(0x0), FLOAT(0.9059998989105225), UNDEF(0x0), FLOAT(7.056999206542969), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41349), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E[E]#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.809999465942383), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(-0.4239999055862427), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.087997436523438), UNDEF(0x0), FLOAT(-158.88494873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7769999504089355), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.7639999389648438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.7159998416900635), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40583), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[E]#M_8#B_0>', UNDEF(0x0), "Huh? Don't tell me...!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.628999710083008), UNDEF(0x0), FLOAT(1.489999771118164), UNDEF(0x0), FLOAT(3.667999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(-159.64300537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.6269989013671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.6630001068115234), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B[7]>', UNDEF(0x0), "Tch, just when things were heatin' up...", UNDEF(0x0), INT(10), UNDEF(0x0), 'You good back there, Rean?!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'I should be able to keep my balance until it slows', UNDEF(0x0), INT(10), UNDEF(0x0), 'down enough! But the engine...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.482999801635742), UNDEF(0x0), FLOAT(1.3899998664855957), UNDEF(0x0), FLOAT(3.8249998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4149999618530273), UNDEF(0x0), FLOAT(167.1829833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), "Yeah—looks like it's completely shut itself off.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(8.034000396728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.4039993286132812), UNDEF(0x0), FLOAT(246.19598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), FLOAT(7.573999404907227), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.4099998474121094), UNDEF(0x0), FLOAT(219.48394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(5.856998443603516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.6409997940063477), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(8.45199966430664), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.9409999847412109), UNDEF(0x0), FLOAT(11.426998138427734), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(7.852998733520508), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.250999450683594), UNDEF(0x0), FLOAT(52.529998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.987998962402344), UNDEF(0x0), FLOAT(4.157999038696289), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.23699951171875), UNDEF(0x0), FLOAT(1.1559996604919434), UNDEF(0x0), FLOAT(-9.177997589111328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.029998779296875), UNDEF(0x0), FLOAT(1.3480000495910645), UNDEF(0x0), FLOAT(-0.1119999885559082), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2423), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.14900016784668), UNDEF(0x0), FLOAT(1.2929997444152832), UNDEF(0x0), FLOAT(1.7909998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.17599999904632568), UNDEF(0x0), FLOAT(155.62799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1479997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Phew... Made it through, somehow.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.5989990234375), UNDEF(0x0), FLOAT(1.484999656677246), UNDEF(0x0), FLOAT(2.37399959564209), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6399998664855957), UNDEF(0x0), FLOAT(19.057998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8409996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(6.608999252319336), UNDEF(0x0), FLOAT(0.008999999612569809), UNDEF(0x0), FLOAT(1.6889996528625488), UNDEF(0x0), FLOAT(51.123992919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Hey, it takes skill, rolling to a stop that clean.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'But anyhow... A hundred to one says we just found', UNDEF(0x0), INT(10), UNDEF(0x0), 'our malfunction.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.809000015258789), UNDEF(0x0), FLOAT(1.3350000381469727), UNDEF(0x0), FLOAT(1.990999698638916), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.716999053955078), UNDEF(0x0), FLOAT(-134.2030029296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.172999382019043), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Right... There's no smoke coming out, and I didn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'hear any parts breaking.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_2#B[6]>', UNDEF(0x0), "The gauges don't suggest it had overheated, either...", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAtamakaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>Better pop it open and look inside, then.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Only question is, where?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.4720001220703125), UNDEF(0x0), FLOAT(1.3020000457763672), UNDEF(0x0), FLOAT(3.0739994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.168999671936035), UNDEF(0x0), FLOAT(17.291000366210938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.167999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "There's something about the way the engine died...", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Mind letting me take a peek at the speed limiter and', UNDEF(0x0), INT(10), UNDEF(0x0), 'safety devices?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), '<KR>The limiter and safety devices...', UNDEF(0x0), INT(10), UNDEF(0x0), "You don't suppose...?!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(7.006999969482422), UNDEF(0x0), FLOAT(0.008999999612569809), UNDEF(0x0), FLOAT(3.296999931335449), UNDEF(0x0), FLOAT(213.68896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(7.812999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.5759992599487305), UNDEF(0x0), FLOAT(246.19598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), FLOAT(6.565999984741211), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.9149999618530273), UNDEF(0x0), FLOAT(261.6849365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(185), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41496), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(41496), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41443), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(0.9010000228881836), UNDEF(0x0), FLOAT(2.280999183654785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2279999852180481), UNDEF(0x0), FLOAT(14.236000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.336999893188477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>Had my doubts, but... Yup. I was right on the mark.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>Looks like the limiter sent a signal to all the safety', UNDEF(0x0), INT(10), UNDEF(0x0), 'devices at once, forcing the engine to shut off.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.409999847412109), UNDEF(0x0), FLOAT(0.8609998226165771), UNDEF(0x0), FLOAT(1.8559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.377998352050781), UNDEF(0x0), FLOAT(40.04499816894531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7379999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "So it's just defective?", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "You'd think anybody involved would've been able to", UNDEF(0x0), INT(10), UNDEF(0x0), 'guess that much—', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Not a defect, actually. Everything's operating", UNDEF(0x0), INT(10), UNDEF(0x0), 'EXACTLY as intended.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3]#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.974998474121094), UNDEF(0x0), FLOAT(1.307999610900879), UNDEF(0x0), FLOAT(2.7769994735717773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.33199989795684814), UNDEF(0x0), FLOAT(35.88899230957031), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1040000915527344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '...In other words, it was engineered to work like this', UNDEF(0x0), INT(10), UNDEF(0x0), 'on purpose.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'Much as I hate to say it, yeah.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), FLOAT(36.50299072265625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.709999084472656), UNDEF(0x0), FLOAT(1.3379998207092285), UNDEF(0x0), FLOAT(2.158999443054199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.56199836730957), UNDEF(0x0), FLOAT(-139.8809814453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.988999366760254), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Someone tampered with the parameters so that the', UNDEF(0x0), INT(10), UNDEF(0x0), 'system would overreact to sudden accelerations', UNDEF(0x0), INT(10), UNDEF(0x0), 'and turns.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_2#M_2#B[6]>', UNDEF(0x0), "What's more, they installed a mechanism that sends a", UNDEF(0x0), INT(10), UNDEF(0x0), 'kill command to the whole driveline at once.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), '<KR>Sounds like a pretty elaborate setup to me.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.33599853515625), UNDEF(0x0), FLOAT(1.4749999046325684), UNDEF(0x0), FLOAT(2.856999397277832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4649999141693115), UNDEF(0x0), FLOAT(108.51300048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0859994888305664), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Not exactly a long list of people who could've done", UNDEF(0x0), INT(10), UNDEF(0x0), 'that much tinkering.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Good point...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.709999084472656), UNDEF(0x0), FLOAT(1.3379998207092285), UNDEF(0x0), FLOAT(2.158999443054199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.56199836730957), UNDEF(0x0), FLOAT(-139.8809814453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.988999366760254), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Sounds like you guys are onto something.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I'll just go ahead and get outta your hair, then.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(185), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.505998611450195), UNDEF(0x0), FLOAT(1.3989996910095215), UNDEF(0x0), FLOAT(1.740999698638916), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.969999313354492), UNDEF(0x0), FLOAT(-140.23895263671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4439997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(22), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Leaving so soon?', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[111111110]#M_0#B_0>', UNDEF(0x0), "Yep. That's enough distractions for one day, and I've", UNDEF(0x0), INT(10), UNDEF(0x0), 'already got plans after this.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Shame that we had to cut the race short halfway', UNDEF(0x0), INT(10), UNDEF(0x0), 'through, but you guys made it one hell of a bout.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_4#M_A#B_0>', UNDEF(0x0), 'And if it helped you out at the same time, even', UNDEF(0x0), INT(10), UNDEF(0x0), 'better.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.892999649047852), UNDEF(0x0), FLOAT(1.425999641418457), UNDEF(0x0), FLOAT(3.2179994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.040999412536621), UNDEF(0x0), FLOAT(3.8540000915527344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2290000915527344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'For sure. Thanks again, Major Emilia.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "It's because of you that we got to the truth behind", UNDEF(0x0), INT(10), UNDEF(0x0), 'this case.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(34588), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "I hadn't expected to compete against you again,", UNDEF(0x0), INT(10), UNDEF(0x0), 'either, much less in a scenario like this.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'It was a good opportunity to redeem ourselves.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), '<KR>For what? You guys were the ones who won the', UNDEF(0x0), INT(10), UNDEF(0x0), 'training exercise...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Still, glad we can all walk away from this with', UNDEF(0x0), INT(10), UNDEF(0x0), 'no regrets.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "Besides, I'm always up for a good competition—even", UNDEF(0x0), INT(10), UNDEF(0x0), 'if I did end up losing.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<KR>Heh. I feel just the same.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), INT(40553), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRunEmilia', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(6.805999755859375), UNDEF(0x0), FLOAT(0.008999999612569809), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(5.958000183105469), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(7.798999786376953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0819997787475586), UNDEF(0x0), FLOAT(307.2979736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.998998641967773), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.631999969482422), UNDEF(0x0), FLOAT(1.622999668121338), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(185), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(185), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(40582), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.833000183105469), UNDEF(0x0), FLOAT(1.0279998779296875), UNDEF(0x0), FLOAT(5.192998886108398), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5849997997283936), UNDEF(0x0), FLOAT(-10.156997680664062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.6959991455078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.38499999046325684), UNDEF(0x0), FLOAT(-5.756999969482422), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(159.28497314453125), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41188), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.316999435424805), UNDEF(0x0), FLOAT(1.425999641418457), UNDEF(0x0), FLOAT(2.800999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.921999931335449), UNDEF(0x0), FLOAT(-158.82000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.61199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Well, that's that.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Ready to head back, now that we know the 'problem'?", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1111111110]#M_2#B_0>', UNDEF(0x0), "Yeah. I'm a bit hesitant to bring it up out in", UNDEF(0x0), INT(10), UNDEF(0x0), 'the open...', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "But we'll need to cut right to the heart of things in", UNDEF(0x0), INT(10), UNDEF(0x0), 'order to resolve this.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR212_04_00

    CallFunction("EVENT_BEGIN", [INT(7324)])
    CallFunction("camera_lookat", [FLOAT(3.721999168395996), FLOAT(1.3940000534057617), FLOAT(7.3339996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.4010000228881836), FLOAT(129.60595703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6419997215270996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(3), INT(0)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(185), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh5005', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'veh5002', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(185), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(185), 'chr5401_c00', INT(0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(185), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_display_name", [INT(40551), 'Moto de Teste'])
    CallFunction("chr_set_display_name", [INT(40552), 'Moto do Crow'])
    CallFunction("chr_set_display_name", [INT(40553), 'Moto da Emilia'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40551), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(185), INT(40553), 'Ride_Point', 'AniEvRideBikeRunEmilia', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniRun'])
    CallFunction("map_start_loop_move", [FLOAT(-70.0), FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.7639999389648438), FLOAT(-0.0), FLOAT(7.013999938964844), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.6269989013671875), FLOAT(0.0), FLOAT(3.7919998168945312), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(2.258999824523926), FLOAT(0.0), FLOAT(3.714999198913574), FLOAT(0.0)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_vibrate", [FLOAT(0.004999998956918716), FLOAT(0.004999998956918716), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-7.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_dir", [INT(20), INT(10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_A#B_0>', 'Ok... Hora de pisar fundo mesmo!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_vibrate", [FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), INT(0), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(40583), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_vibrate", [FLOAT(0.004999998956918716), FLOAT(0.004999998956918716), INT(0), INT(0), INT(1), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("EMO_BIKKURI", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E[E]#M[H]#B_0'])
    CallFunction("chr_look_dir", [INT(20), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.8859996795654297), FLOAT(0.809999942779541), FLOAT(7.258998870849609), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.050998687744141), FLOAT(0.7359998226165771), FLOAT(11.994998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    CallFunction("camera_lookat", [FLOAT(4.396999359130859), FLOAT(0.9059998989105225), FLOAT(7.056999206542969), INT(4), INT(0), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-4.0), INT(1)])
    CallFunction("chr_move_forward", [INT(40551), INT(-20), FLOAT(1.5), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(1), INT(3)])
    CallFunction("sound_play_se", [INT(41349), FLOAT(3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40580), INT(2)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_look_dir", [INT(22), INT(0), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(30), FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B[7]'])
    CallFunction("chr_face", [INT(185), '#E[E]#M_2#B[3]'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.809999465942383), FLOAT(1.299999713897705), FLOAT(-0.4239999055862427), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.087997436523438), FLOAT(-158.88494873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7769999504089355), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("map_reset_loop_move", [])
    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.5)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.7639999389648438), FLOAT(0.0), FLOAT(-0.7159998416900635), FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(42171), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40583), FLOAT(0.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E[E]#M_8#B_0>', 'Hã? Não me diga que...!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-3.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(5.628999710083008), FLOAT(1.489999771118164), FLOAT(3.667999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.6999998092651367), FLOAT(-159.64300537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(40552), FLOAT(5.6269989013671875), FLOAT(0.0), FLOAT(2.6630001068115234), FLOAT(0.5), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(0), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B[7]>', 'Tch, logo quando as coisas tavam esquentando...', INT(10), 'Tudo bem aí atrás, Rean?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_6#M_2#B_0>', 'Eu devo conseguir manter o equilíbrio até desacelerar', INT(10), 'o suficiente! Mas o motor...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(2.482999801635742), FLOAT(1.3899998664855957), FLOAT(3.8249998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4149999618530273), FLOAT(167.1829833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5799999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_2#B[3]>', 'É—parece que ele desligou completamente sozinho.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunction("sound_stop_se", [INT(42171), INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("StopMapLoop", [])
    CallFunction("map_reset_loop_move", [])
    CallFunction("camera_vibrate", [INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(22), INT(40552)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(185), INT(40553)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(8.034000396728516), FLOAT(0.0), FLOAT(2.4039993286132812), FLOAT(246.19598388671875)])
    CallFunction("chr_set_pos", [INT(185), FLOAT(7.573999404907227), FLOAT(0.0), FLOAT(3.4099998474121094), FLOAT(219.48394775390625)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(5.856998443603516), FLOAT(0.0), FLOAT(1.6409997940063477), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(8.45199966430664), FLOAT(0.0), FLOAT(0.9409999847412109), FLOAT(11.426998138427734)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(7.852998733520508), FLOAT(0.0), FLOAT(5.250999450683594), FLOAT(52.529998779296875)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvRideBikeWait', INT(-1)])
    Command("SetAnimation", [INT(22), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(185), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniEvRideBikeWait', INT(-1)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniWait', INT(-1)])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(185), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(20), INT(0)])
    CallFunction("chr_look_reset", [INT(22), INT(0)])
    CallFunction("chr_look_reset", [INT(185), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFLoop'])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.987998962402344), FLOAT(4.157999038696289), FLOAT(-0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.23699951171875), FLOAT(1.1559996604919434), FLOAT(-9.177997589111328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(0)])
    CallFunction("camera_lookat", [FLOAT(6.029998779296875), FLOAT(1.3480000495910645), FLOAT(-0.1119999885559082), INT(3), INT(2), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("SOUND_PLAY_BGM", [INT(2423), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.14900016784668), FLOAT(1.2929997444152832), FLOAT(1.7909998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.17599999904632568), FLOAT(155.62799072265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1479997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(5), INT(0)])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_2#B_0>', 'Ufa... Conseguimos, de alguma forma.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.5989990234375), FLOAT(1.484999656677246), FLOAT(2.37399959564209), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6399998664855957), FLOAT(19.057998657226562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8409996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(20), INT(40551)])
    Command("SetAnimation", [INT(20), INT(2), 'AniWait', INT(-1)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniWait', INT(-1)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(6.608999252319336), FLOAT(0.008999999612569809), FLOAT(1.6889996528625488), FLOAT(51.123992919921875)])
    CallFunction("chr_look_chr", [INT(185), INT(20), FLOAT(1.5)])
    Command("SetAnimation", [INT(22), INT(0), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', 'Ei, precisa de habilidade pra parar suave assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B_0>', 'Mas enfim... Aposto cem contra um que acabamos', INT(10), 'de encontrar o nosso defeito.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(6.809000015258789), FLOAT(1.3350000381469727), FLOAT(1.990999698638916), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.716999053955078), FLOAT(-134.2030029296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.172999382019043), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_2#B_0>', 'Certo... Não tá saindo fumaça, e eu não', INT(10), 'ouvi nenhuma peça quebrando.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_2#B[6]>', 'Os medidores também não sugerem superaquecimento...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvAtamakaki'])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_2#B_0>', '<KR>Melhor abrir e dar uma olhada dentro, então.', INT(10), 'A única questão é: onde?'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_TEN", [INT(185), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(185), INT(-15), INT(20), INT(1)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(7.4720001220703125), FLOAT(1.3020000457763672), FLOAT(3.0739994049072266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.168999671936035), FLOAT(17.291000366210938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.167999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_2#B_0>', 'Tem algo estranho no jeito que o motor morreu...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_0#B_0>', 'Se importa se eu der uma espiada no limitador de velocidade', INT(10), 'e nos dispositivos de segurança?'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA_NO_SE", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_look_chr", [INT(22), INT(185), FLOAT(0.75)])
    CallFunction("chr_look_chr", [INT(20), INT(185), FLOAT(0.5)])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(20), '<#E[E]#M_2#B_0>', '<KR>O limitador e os dispositivos de segurança...', INT(10), 'Você não acha que...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(7.006999969482422), FLOAT(0.008999999612569809), FLOAT(3.296999931335449), FLOAT(213.68896484375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(7.812999725341797), FLOAT(0.0), FLOAT(2.5759992599487305), FLOAT(246.19598388671875)])
    CallFunction("chr_set_pos", [INT(185), FLOAT(6.565999984741211), FLOAT(-0.0), FLOAT(1.9149999618530273), FLOAT(261.6849365234375)])
    CallFunction("chr_look_chr", [INT(185), INT(65535), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(185), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(185), INT(0)])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(185), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvSquatLoop'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvMaekagamiLoop'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiLoop'])
    CallFunction("sound_play_se", [INT(41496), INT(3), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(41496), FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41443), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(7.0), FLOAT(0.9010000228881836), FLOAT(2.280999183654785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.2279999852180481), FLOAT(14.236000061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.336999893188477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_2#B_0>', '<KR>Tinha minhas dúvidas, mas... É. Eu acertei na mosca.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(185), INT(10), INT(-20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_2#B_0>', '<KR>Parece que o limitador mandou um sinal pra todos os dispositivos', INT(10), 'de segurança de uma vez, forçando o motor a desligar.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(6.409999847412109), FLOAT(0.8609998226165771), FLOAT(1.8559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.377998352050781), FLOAT(40.04499816894531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7379999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40551)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiTeburi'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B_0>', 'Então está apenas com defeito?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_2#B_0>', 'Você pensaria que qualquer um envolvido teria conseguido', INT(10), 'adivinhar isso—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[3]#M_2#B_0>', 'Não é um defeito, na verdade. Tá tudo operando', INT(10), 'EXATAMENTE como planejado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(20), INT(65535), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[3]#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(6.974998474121094), FLOAT(1.307999610900879), FLOAT(2.7769994735717773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.33199989795684814), FLOAT(35.88899230957031), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1040000915527344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(40551)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvMaekagamiEnd'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(185), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0>', '...Em outras palavras, foi projetado pra funcionar assim', INT(10), 'de propósito.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvSquatEnd'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(185), INT(-10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(185), '<#E[1]#M_2#B_0>', 'Por mais que eu odeie dizer isso, é.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_turn_to", [INT(185), FLOAT(36.50299072265625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(6.709999084472656), FLOAT(1.3379998207092285), FLOAT(2.158999443054199), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.56199836730957), FLOAT(-139.8809814453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.988999366760254), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(185), '#E_0#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(185), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(185), INT(20), FLOAT(0.5)])
    CallFunction("chr_wait_turn", [INT(185)])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_2#B_0>', 'Alguém mexeu nos parâmetros para que o', INT(10), 'sistema reagisse exageradamente a acelerações', INT(10), 'e curvas bruscas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_2#M_2#B[6]>', 'Além disso, instalaram um mecanismo que envia um', INT(10), 'comando de corte pra todo o sistema de transmissão de uma vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_A#M_2#B_0>', '<KR>Parece um esquema bem elaborado pra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.33599853515625), FLOAT(1.4749999046325684), FLOAT(2.856999397277832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.4649999141693115), FLOAT(108.51300048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0859994888305664), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0>', 'Não é exatamente uma lista longa de pessoas que poderiam', INT(10), 'ter feito tanta modificação.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvSian'])
    CallFunction("chr_look_chr", [INT(20), INT(65535), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[3]#M_2#B_0>', 'Bem observado...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(6.709999084472656), FLOAT(1.3379998207092285), FLOAT(2.158999443054199), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.56199836730957), FLOAT(-139.8809814453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.988999366760254), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(185), '<#E[1]#M_0#B_0>', 'Parece que vocês descobriram alguma coisa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_0#B_0>', 'Eu vou indo nessa e deixar vocês em paz, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA_NO_SE", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvSianEnd'])
    CallFunction("chr_look_chr", [INT(20), INT(185), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(185), FLOAT(0.75)])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.505998611450195), FLOAT(1.3989996910095215), FLOAT(1.740999698638916), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.969999313354492), FLOAT(-140.23895263671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4439997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(185), INT(22), INT(1)])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_0#B_0>', '<KR>Já vai tão cedo?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(185), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(185), '<#E[111111110]#M_0#B_0>', 'É. Chega de distrações por hoje, e eu', INT(10), 'já tenho planos depois disso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(185), INT(20), INT(1)])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', 'Uma pena termos que cortar a corrida no meio,', INT(10), 'mas vocês fizeram uma disputa e tanto.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFTeburi'])
    Command("Cmd_text_06", [INT(185), '<#E_4#M_A#B_0>', 'E se isso ajudou vocês ao mesmo tempo, melhor', INT(10), 'ainda.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(6.892999649047852), FLOAT(1.425999641418457), FLOAT(3.2179994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.040999412536621), FLOAT(3.8540000915527344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2290000915527344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'Com certeza. Obrigado de novo, Major Emilia.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_A#B_0>', 'É graças a você que chegamos à verdade por trás', INT(10), 'deste caso.'])
    CallFunction("wait_prompt", [])
    CallFunction("flag", [INT(34588)])
    JumpWhenFalse("Loc_57", LoadResult(0))
    Command("SetAnimation", [INT(20), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_A#B_0>', 'Eu também não esperava competir contra você de novo,', INT(10), 'muito menos num cenário assim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'Foi uma boa oportunidade pra nos redimirmos.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFEnd'])
    Command("Cmd_text_06", [INT(185), '<#E[1]#M_A#B_0>', '<KR>Pelo quê? Vocês que venceram o', INT(10), 'exercício de treinamento...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', '<KR>Ainda assim, fico feliz que todos possamos sair dessa sem', INT(10), 'arrependimentos.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_58')

    Label("Loc_57")

    Command("SetAnimation", [INT(20), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_A#B_0>', 'Além do mais, tô sempre pronta pra uma boa competição—mesmo', INT(10), 'que eu tenha acabado perdendo.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(185), INT(2), 'AniEvUdegumiFEnd'])
    Command("Cmd_text_06", [INT(185), '<#E_0#M_A#B_0>', '<KR>Heh. Eu sinto o mesmo.'])
    CallFunction("wait_prompt", [])

    Label("Loc_58")

    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_face", [INT(185), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(185), INT(0)])
    Command("SetAnimation", [INT(40553), INT(3), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(185), INT(40553), 'Ride_Point', 'AniEvRideBikeRunEmilia', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(6.805999755859375), FLOAT(0.008999999612569809), FLOAT(2.1409997940063477), FLOAT(5.958000183105469)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(7.798999786376953), FLOAT(0.0), FLOAT(3.0819997787475586), FLOAT(307.2979736328125)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(5.998998641967773), FLOAT(0.0), FLOAT(10.631999969482422), FLOAT(1.622999668121338)])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(185), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(185), INT(0)])
    CallFunction("sound_play_se", [INT(40582), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(6.833000183105469), FLOAT(1.0279998779296875), FLOAT(5.192998886108398), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.5849997997283936), FLOAT(-10.156997680664062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.6959991455078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(0)])
    CallFunction("camera_rotate", [FLOAT(-0.38499999046325684), FLOAT(-5.756999969482422), FLOAT(-0.0), INT(3), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(40553), FLOAT(5.761999130249023), FLOAT(0.0), FLOAT(159.28497314453125), INT(8), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41188), FLOAT(-3.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.316999435424805), FLOAT(1.425999641418457), FLOAT(2.800999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.921999931335449), FLOAT(-158.82000732421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.61199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_A#B_0>', 'Bem, é isso aí.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_A#B_0>', "Prontos pra voltar, agora que sabemos o 'problema'?"])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(20), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E[1111111110]#M_2#B_0>', 'Sim. Estou um pouco hesitante em expor isso', INT(10), 'abertamente...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0>', 'Mas vamos precisar ir direto ao ponto pra', INT(10), 'resolver isso.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c03d
    set_current_function("QSR212_04_00_END")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR212_04_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c08e
    set_current_function("CN_20_00_02")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(3322), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6499996185302734), UNDEF(0x0), FLOAT(1.2549996376037598), UNDEF(0x0), FLOAT(1.6879997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.114999771118164), UNDEF(0x0), FLOAT(172.699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8809998035430908), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vbike011', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vbike040', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0), '', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40553), UNDEF(0x0), '', UNDEF(0x0), 'AniEvRideScooterRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.3299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(5.491998672485352), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(3.692999839782715), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.6649999618530273), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_8#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_8#M_2#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7809998989105225), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B[7]>', UNDEF(0x0), 'Jeez, what are you, children?!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3759994506835938), UNDEF(0x0), FLOAT(0.9129998683929443), UNDEF(0x0), FLOAT(1.5939998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0639991760253906), UNDEF(0x0), FLOAT(161.32098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5129995346069336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[8]#M_A#B[3]>', UNDEF(0x0), "<K>Haha. Sorry. I couldn't help myself.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), '<KR>Cut us some slack—you know how guys can be.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_4#M_0#B[7]>', UNDEF(0x0), "<KR>Anyway, how's that scooter working out for you?", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.370999336242676), UNDEF(0x0), FLOAT(1.0119996070861816), UNDEF(0x0), FLOAT(1.7129998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5329999923706055), UNDEF(0x0), FLOAT(-152.375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4119997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[111110]#M_4#B[5]>', UNDEF(0x0), "It's really comfy! It might not go very fast, but it", UNDEF(0x0), INT(10), UNDEF(0x0), 'handles really well.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_0#M_0#B[5]>', UNDEF(0x0), "I think it'd be perfect for my work commute and", UNDEF(0x0), INT(10), UNDEF(0x0), 'grabbing groceries and things.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.299999237060547), UNDEF(0x0), FLOAT(1.2279996871948242), UNDEF(0x0), FLOAT(1.2760000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.20899999141693115), UNDEF(0x0), FLOAT(-150.21099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5159997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(169), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[11110]#M_A#B_0>', UNDEF(0x0), "It looks pretty easy to steer, so I bet it'd even be a", UNDEF(0x0), INT(10), UNDEF(0x0), 'good fit for students.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), 'Seeing how popular bikes have become in the', UNDEF(0x0), INT(10), UNDEF(0x0), "Empire, it'd be nice if students could get licenses, too.", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_4#M_4#B[7]>', UNDEF(0x0), "Oh, that's a good idea! I bet we'd get more students", UNDEF(0x0), INT(10), UNDEF(0x0), 'commuting from outside the dorms!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_2#M_4#B[7]>', UNDEF(0x0), 'We should talk to the academy about it when we get', UNDEF(0x0), INT(10), UNDEF(0x0), 'back to the Empire!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), '<KR>You two really are a couple of workaholics.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_20_00_02

    CallFunction("EVENT_BEGIN", [INT(3322)])
    CallFunction("camera_lookat", [FLOAT(3.6499996185302734), FLOAT(1.2549996376037598), FLOAT(1.6879997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.114999771118164), FLOAT(172.699951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8809998035430908), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vbike011', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vbike040', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("MoveCar_L2100", [])
    CallFunction("CHR_DISABLE", [INT(40870)])
    CallFunction("CHR_DISABLE", [INT(40871)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40551), '', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(169), INT(40553), '', 'AniEvRideScooterRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniRun'])
    CallFunction("chr_play_animeclip", [INT(40551), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(169), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.3299999237060547), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(5.491998672485352), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(3.692999839782715), FLOAT(0.0), FLOAT(1.6649999618530273), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E_8#M_2#B[3]'])
    CallFunction("chr_face", [INT(22), '#E_8#M_2#B[7]'])
    CallFunction("chr_face", [INT(169), '#E[7]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_distance", [FLOAT(0.7809998989105225), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(42171), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B[7]>', 'Credo, o que vocês são, crianças?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("camera_lookat", [FLOAT(3.3759994506835938), FLOAT(0.9129998683929443), FLOAT(1.5939998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0639991760253906), FLOAT(161.32098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5129995346069336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E[8]#M_A#B[3]>', '<K>Haha. Desculpa. Não consegui me segurar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E[1]#M_4#B_0>', '<KR>Dá um desconto—você sabe como os caras são.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_4#M_0#B[7]>', '<KR>Enfim, o que tá achando dessa scooter?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.370999336242676), FLOAT(1.0119996070861816), FLOAT(1.7129998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.5329999923706055), FLOAT(-152.375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4119997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_YES", [INT(169), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(169), '<#E[111110]#M_4#B[5]>', 'É muito confortável! Pode não ser muito rápida, mas', INT(10), 'é muito boa de pilotar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_0#M_0#B[5]>', 'Acho que seria perfeita pro meu trajeto pro trabalho e', INT(10), 'fazer compras e tal.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.299999237060547), FLOAT(1.2279996871948242), FLOAT(1.2760000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.20899999141693115), FLOAT(-150.21099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5159997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(20), INT(169), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(20), '<#E[11110]#M_A#B_0>', 'Parece bem fácil de guiar, então aposto que seria', INT(10), 'uma boa até pra estudantes.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_4#B_0>', 'Vendo como motos ficaram populares no', INT(10), 'Império, seria legal se estudantes pudessem tirar carteira também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_4#M_4#B[7]>', 'Ah, essa é uma boa ideia! Aposto que teríamos mais estudantes', INT(10), 'vindo de fora dos dormitórios!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_2#M_4#B[7]>', 'Devíamos falar com a academia sobre isso quando', INT(10), 'voltarmos pro Império!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(22), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_4#B_0>', '<KR>Vocês dois são mesmo viciados em trabalho.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunction("sound_stop_se", [INT(42171), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3ccdf
    set_current_function("CN_20_00_02_END")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_20_00_02_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3cd30
    set_current_function("CN_20_00_03")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(3323), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.918999671936035), UNDEF(0x0), FLOAT(0.5889999866485596), UNDEF(0x0), FLOAT(4.719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.035999998450279236), UNDEF(0x0), FLOAT(-113.53598022460938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.494999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vbike011', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vbike040', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40551), UNDEF(0x0), '', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40553), UNDEF(0x0), '', UNDEF(0x0), 'AniEvRideScooterRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.0369997024536133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.6449999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(3.607999801635742), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.8849992752075195), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.232999801635742), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.2869997024536133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(62100), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9099998474121094), UNDEF(0x0), FLOAT(1.4439997673034668), UNDEF(0x0), FLOAT(4.024999618530273), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.831998825073242), UNDEF(0x0), FLOAT(-117.41799926757812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0729999542236328), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_A#B[5]>', UNDEF(0x0), "So this is what your ETWS feels like... It's pretty", UNDEF(0x0), INT(10), UNDEF(0x0), 'hard to control.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<KR>Heh. That's because I've tuned her just the way I", UNDEF(0x0), INT(10), UNDEF(0x0), 'like it.', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7819995880126953), UNDEF(0x0), FLOAT(1.4279999732971191), UNDEF(0x0), FLOAT(1.4279999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.935997009277344), UNDEF(0x0), FLOAT(-150.06500244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3369998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_4#B[3]>', UNDEF(0x0), "But hey, you ain't doin' too bad a job. What say we—", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6429996490478516), UNDEF(0x0), FLOAT(1.4509997367858887), UNDEF(0x0), FLOAT(3.6519994735717773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.441997528076172), UNDEF(0x0), FLOAT(157.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1369996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_4#B[7]>', UNDEF(0x0), "You're on!", UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7209997177124023), UNDEF(0x0), FLOAT(0.7819998264312744), UNDEF(0x0), FLOAT(7.278999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.42100000381469727), UNDEF(0x0), FLOAT(0.8529999256134033), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.968997955322266), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(2.0369997024536133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(43.12300109863281), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(3.607999801635742), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(45.36299133300781), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41495), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.821998596191406), UNDEF(0x0), FLOAT(1.0689997673034668), UNDEF(0x0), FLOAT(1.4619998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.855998992919922), UNDEF(0x0), FLOAT(-12.241996765136719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0759997367858887), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.060998916625977), UNDEF(0x0), FLOAT(1.2839999198913574), UNDEF(0x0), FLOAT(1.681999683380127), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.01200008392334), UNDEF(0x0), FLOAT(4.408998489379883), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0759997367858887), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.215000152587891), UNDEF(0x0), FLOAT(1.180999755859375), UNDEF(0x0), FLOAT(1.36899995803833), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.863999366760254), UNDEF(0x0), FLOAT(165.42596435546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0190000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), 'Huh?! Again?! Jeez, wait for meeee!', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_20_00_03

    CallFunction("EVENT_BEGIN", [INT(3323)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.918999671936035), FLOAT(0.5889999866485596), FLOAT(4.719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.035999998450279236), FLOAT(-113.53598022460938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.494999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vbike011', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vbike040', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("MoveCar_L2100", [])
    CallFunction("CHR_DISABLE", [INT(40870)])
    CallFunction("CHR_DISABLE", [INT(40871)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40551), '', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(169), INT(40553), '', 'AniEvRideScooterRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniRun'])
    CallFunction("chr_play_animeclip", [INT(40551), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(169), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(2.0369997024536133), FLOAT(0.0), FLOAT(1.6449999809265137), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(3.607999801635742), FLOAT(0.0), FLOAT(3.8849992752075195), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(5.232999801635742), FLOAT(0.0), FLOAT(1.2869997024536133), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(169), '#E_0#M_0#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(62100)])
    CallFunction("sound_play_se", [INT(42171), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-4.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(3.9099998474121094), FLOAT(1.4439997673034668), FLOAT(4.024999618530273), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.831998825073242), FLOAT(-117.41799926757812), FLOAT(-0.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0729999542236328), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.25)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_A#B[5]>', 'Então é essa a sensação da sua ETWS... É bem', INT(10), 'difícil de controlar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E[1]#M_0#B_0>', '<KR>Heh. Isso é porque eu a ajustei do jeitinho que eu', INT(10), 'gosto.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7819995880126953), FLOAT(1.4279999732971191), FLOAT(1.4279999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.935997009277344), FLOAT(-150.06500244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3369998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_4#B[3]>', 'Mas ei, você não tá mandando mal não. Que tal a gente—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.6429996490478516), FLOAT(1.4509997367858887), FLOAT(3.6519994735717773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.441997528076172), FLOAT(157.55999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1369996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_4#B[7]>', 'Tô dentro!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(2.7209997177124023), FLOAT(0.7819998264312744), FLOAT(7.278999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.42100000381469727), FLOAT(0.8529999256134033), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.968997955322266), INT(2), INT(3), INT(-1)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55285'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEv55285'])
    CallFunction("chr_look_reset", [INT(22), FLOAT(0.2999999523162842)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(2.0369997024536133), FLOAT(0.0), FLOAT(43.12300109863281), multiply(FLOAT(1.0), INT(5)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_reset", [INT(20), FLOAT(0.2999999523162842)])
    CallFunction("chr_move_to", [INT(40552), FLOAT(3.607999801635742), FLOAT(0.0), FLOAT(45.36299133300781), multiply(FLOAT(1.0), INT(5)), INT(1), INT(0)])
    CallFunction("sound_stop_se", [INT(42066), INT(2)])
    CallFunction("sound_play_se", [INT(41495), FLOAT(-1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_set_se_volume", [INT(42171), FLOAT(-4.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(4.821998596191406), FLOAT(1.0689997673034668), FLOAT(1.4619998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.855998992919922), FLOAT(-12.241996765136719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0759997367858887), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(169), '#E_4#M_2#B_0'])
    CallFunction("camera_lookat", [FLOAT(5.060998916625977), FLOAT(1.2839999198913574), FLOAT(1.681999683380127), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.01200008392334), FLOAT(4.408998489379883), FLOAT(-0.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0759997367858887), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.215000152587891), FLOAT(1.180999755859375), FLOAT(1.36899995803833), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.863999366760254), FLOAT(165.42596435546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0190000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_6#B_0>', 'Hã?! De novo?! Poxa, esperem por miiiim!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_se", [INT(42171), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3dc7d
    set_current_function("CN_20_00_03_END")
    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_20_00_03_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3dca1
    set_current_function("Insa_01b")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(9201), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point3', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0310_c05Megane', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.599998474121094), UNDEF(0x0), FLOAT(-165.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.439998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.39999771118164), UNDEF(0x0), FLOAT(-65.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.439998626708984), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_01b

    CallFunction("EVENT_BEGIN", [INT(9201)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", add(INT(40000), INT(104)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", add(INT(40000), INT(105)))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5003_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr5005_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0006', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'veh5001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_3"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_2"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point3', LoadVar("VAR_4"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_5"), 'Ride_Point', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniAttachEqu0310_c05Megane', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvRideBikeRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(2.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_5"), FLOAT(5.0), INT(0), INT(-1), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(3.0), FLOAT(0.9939999580383301), FLOAT(0.08899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.599998474121094), FLOAT(-165.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.439998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.5), FLOAT(0.9939999580383301), FLOAT(0.08899998664855957), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.39999771118164), FLOAT(-65.0), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.439998626708984), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_60")

    JumpWhenFalse("Loc_59", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_60')

    Label("Loc_59")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()

    compile()

script()