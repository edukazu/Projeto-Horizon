from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m5100",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_CUTIN_LU",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.3999996185302734), FLOAT(0.0), INT(170), INT(2)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_CUTIN_RD",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.3999996185302734), FLOAT(0.0), INT(190), INT(2)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_CUTIN_RU",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.3999996185302734), FLOAT(0.0), INT(190), INT(2)],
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
	name= "CHR_HEAD_AROUND_L",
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
	name= "CHR_LOOK_RESET",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842)],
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
	name= "EMO_PA",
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
	name= "EV_03A_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03A_00_00_END",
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
	name= "MP_SPOT_251",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ONE_CAMERA_EV",
	input_args  = [],
	output_args = [],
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
	name= "QSM010_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM010_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM010_00_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM010_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM010_00_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR301_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR301_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR302_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR302_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR302_04_00_TOWA_DASH",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR302_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSR302_04_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QuestBattleFind",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "QuestBattleResult",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "QuestEnd",
	input_args  = [UNDEF(0x1)],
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
	name= "TK_npc_setting_JED",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Tbox_SET",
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
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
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
	name= "chr_set_animeclip_frame_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_dynamic_bone_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(0)],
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
	name= "chr_set_joint_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_set_move_end_turn",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(1)],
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
	name= "chr_set_stealth",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_update",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "event_reset_talk_chr_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "item_add",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_change_env",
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
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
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
	name= "menu_is_canceled",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "mes_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_effect_close_wait",
	input_args  = [],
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
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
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
	name= "ui_chapter_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_create_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_cutin_add_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "ui_open_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_cutin_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(-1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_cutin_vertex",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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

#-------------------------
#original file addr: 0x14c68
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
#original file addr: 0x14c7a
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
#original file addr: 0x14c90
    set_current_function("reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag

    Command("Cmd_system_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14ca6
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
#original file addr: 0x14cc1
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
#original file addr: 0x14cd7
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
#original file addr: 0x14d01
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
#original file addr: 0x14d1c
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
#original file addr: 0x14d37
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
#original file addr: 0x14d5c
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
#original file addr: 0x14d7c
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
#original file addr: 0x14da6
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
#original file addr: 0x14dc1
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
#original file addr: 0x14df5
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
#original file addr: 0x14e1f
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
#original file addr: 0x14e35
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
#original file addr: 0x14e50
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
#original file addr: 0x14e70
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
#original file addr: 0x14e9a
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
#original file addr: 0x14eb0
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
#original file addr: 0x14ed5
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
#original file addr: 0x14eff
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
#original file addr: 0x14f1a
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
#original file addr: 0x14f49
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
#original file addr: 0x14f78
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
#original file addr: 0x14fa7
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
#original file addr: 0x14fcc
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
#original file addr: 0x14ff1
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
#original file addr: 0x1500c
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
#original file addr: 0x15022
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
#original file addr: 0x15047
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
#original file addr: 0x1506c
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
#original file addr: 0x15082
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
#original file addr: 0x1508f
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
#original file addr: 0x150af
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
#original file addr: 0x150e8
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
#original file addr: 0x15103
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
#original file addr: 0x15123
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
#original file addr: 0x15135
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
#original file addr: 0x15150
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
#original file addr: 0x15166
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
#original file addr: 0x15173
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
#original file addr: 0x1518a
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
#original file addr: 0x151a0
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
#original file addr: 0x151b6
    set_current_function("map_change_env")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_change_env

    Command("Cmd_map_0A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x151cc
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
#original file addr: 0x151f1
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
#original file addr: 0x1520c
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
#original file addr: 0x15231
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
#original file addr: 0x15251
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
#original file addr: 0x15271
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
#original file addr: 0x15291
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
#original file addr: 0x152a7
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
#original file addr: 0x152c2
    set_current_function("chr_set_dynamic_bone_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(95), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_influence

    Command("Cmd_characters_5F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x152ec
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
#original file addr: 0x15311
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
#original file addr: 0x1532c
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
#original file addr: 0x15342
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
#original file addr: 0x1535d
    set_current_function("chr_set_joint_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_pos

    Command("Cmd_characters_83", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15396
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
#original file addr: 0x153cf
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
#original file addr: 0x15403
    set_current_function("EMO_PA")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15442
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15481
    set_current_function("EMO_TEN")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x154c0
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
#original file addr: 0x154ef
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
#original file addr: 0x1550a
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
#original file addr: 0x1552f
    set_current_function("chr_set_move_end_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_end_turn

    Command("Cmd_characters_A4", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15559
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
#original file addr: 0x15570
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
#original file addr: 0x1558b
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
#original file addr: 0x155ab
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
#original file addr: 0x155ca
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
#original file addr: 0x155f1
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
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
#original file addr: 0x15652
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
#original file addr: 0x1566a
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
#original file addr: 0x1568e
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
#original file addr: 0x1569b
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
#original file addr: 0x156bb
    set_current_function("event_reset_talk_chr_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_reset_talk_chr_flag

    Command("Cmd_event_21", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x156d6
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
#original file addr: 0x156f1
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
#original file addr: 0x156fe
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
#original file addr: 0x15714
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
#original file addr: 0x1572a
    set_current_function("mes_effect_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

#Instructions mes_effect_close_wait

    Command("Cmd_text_0F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15737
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
#original file addr: 0x1575c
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
#original file addr: 0x1577c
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
#original file addr: 0x157a6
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
#original file addr: 0x157bc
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
#original file addr: 0x157ce
    set_current_function("menu_is_canceled")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_is_canceled

    Command("Cmd_menu_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x157e0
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
#original file addr: 0x15805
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
#original file addr: 0x15834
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
#original file addr: 0x15859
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
#original file addr: 0x158b0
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
#original file addr: 0x15907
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
#original file addr: 0x15931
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
#original file addr: 0x1594c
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
#original file addr: 0x15971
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
#original file addr: 0x159b1
    set_current_function("item_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_add

    Command("Cmd_unknown_6_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x159d1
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
#original file addr: 0x15a05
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
#original file addr: 0x15a1b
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
#original file addr: 0x15a40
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
#original file addr: 0x15a6a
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
#original file addr: 0x15a94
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
#original file addr: 0x15aaa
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
#original file addr: 0x15aca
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
#original file addr: 0x15ae5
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
#original file addr: 0x15b1e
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
#original file addr: 0x15b43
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
#original file addr: 0x15b59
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
#original file addr: 0x15b7e
    set_current_function("ui_chapter_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_chapter_name_visual

    Command("Cmd_ui_0A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15b9e
    set_current_function("ui_create_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_create_cutin

    Command("Cmd_ui_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15bbe
    set_current_function("ui_set_cutin_vertex")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_cutin_vertex

    Command("Cmd_ui_0E", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15bed
    set_current_function("ui_cutin_add_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_cutin_add_chr

    Command("Cmd_ui_0F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15c08
    set_current_function("ui_set_cutin_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_cutin_camera

    Command("Cmd_ui_10", [LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_10", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15c4b
    set_current_function("ui_open_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_cutin

    Command("Cmd_ui_11", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15c66
    set_current_function("ui_close_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_close_cutin

    Command("Cmd_ui_12", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15c81
    set_current_function("CROSS_FADE")
    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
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
#original file addr: 0x15cc1
    set_current_function("DOF_ON")
    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 132,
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
#original file addr: 0x15d6f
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
#original file addr: 0x15da5
    set_current_function("CHR_HEAD_AROUND_L")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_look_dir_AroundL', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_AROUND_L

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_look_dir_AroundL', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15ddb
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_LOOK_RESET

    CallFunction("chr_look_reset", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_look_dir", [LoadVar("PARAM_1"), FLOAT(0.0), FLOAT(0.0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15e24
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
#original file addr: 0x16dad
    set_current_function("CHR_ERASE")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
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
#original file addr: 0x16dec
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16e2e
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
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
#original file addr: 0x16f19
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16f49
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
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
#original file addr: 0x16fe0
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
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
#original file addr: 0x1706f
    set_current_function("QuestEnd")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnQuestEnd', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestEnd

    CallFunctionFromAnotherScript("system", "OnQuestEnd", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1708e
    set_current_function("QuestBattleFind")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.FindQuestMonster', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestBattleFind

    CallFunctionFromAnotherScript("system", "FindQuestMonster", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x170ad
    set_current_function("QuestBattleResult")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.BattleQuestResult', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestBattleResult

    CallFunctionFromAnotherScript("system", "BattleQuestResult", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x170cc
    set_current_function("CHR_CUTIN_RD")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1920), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(1920), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions CHR_CUTIN_RD

    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("PARAM_4"), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_4"), INT(2)])
    CallFunction("ui_create_cutin", [LoadVar("PARAM_5"), INT(2), INT(-1)])
    CallFunction("ui_cutin_add_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4")])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(0), subtract(INT(1920), INT(550)), subtract(INT(1080), INT(550)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(1), INT(1920), subtract(INT(1080), INT(550)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(2), subtract(INT(1920), INT(650)), subtract(INT(1080), INT(75)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(3), INT(1920), subtract(INT(1080), INT(75)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_camera", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_2"), LoadVar("PARAM_3"), INT(0), INT(0), LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0"), FLOAT(-1.0)])
    CallFunction("ui_open_cutin", [LoadVar("PARAM_5"), FLOAT(0.2999999523162842)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x172a7
    set_current_function("CHR_CUTIN_LU")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(650), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(550), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions CHR_CUTIN_LU

    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("PARAM_4"), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_4"), INT(2)])
    CallFunction("ui_create_cutin", [LoadVar("PARAM_5"), INT(2), INT(-1)])
    CallFunction("ui_cutin_add_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4")])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(0), INT(0), add(INT(75), INT(0)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(1), INT(650), add(INT(75), INT(0)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(2), INT(0), add(INT(75), INT(450)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(3), INT(550), add(INT(75), INT(450)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_camera", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_2"), LoadVar("PARAM_3"), INT(0), INT(0), LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0"), FLOAT(-1.0)])
    CallFunction("ui_open_cutin", [LoadVar("PARAM_5"), FLOAT(0.2999999523162842)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17474
    set_current_function("CHR_CUTIN_RU")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1920), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(1920), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions CHR_CUTIN_RU

    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("PARAM_4"), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_4"), INT(2)])
    CallFunction("ui_create_cutin", [LoadVar("PARAM_5"), INT(2), INT(-1)])
    CallFunction("ui_cutin_add_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4")])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(0), subtract(INT(1920), INT(650)), add(INT(75), INT(0)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(1), INT(1920), add(INT(75), INT(0)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(2), subtract(INT(1920), INT(550)), add(INT(75), INT(450)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_vertex", [LoadVar("PARAM_5"), INT(3), INT(1920), add(INT(75), INT(450)), FLOAT(0.0), INT(0)])
    CallFunction("ui_set_cutin_camera", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_2"), LoadVar("PARAM_3"), INT(0), INT(0), LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0"), FLOAT(-1.0)])
    CallFunction("ui_open_cutin", [LoadVar("PARAM_5"), FLOAT(0.2999999523162842)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1764f
    set_current_function("ONE_CAMERA_EV")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'system.FC_OneCamEV_CameraSwing', UNDEF(0x0)],
    )

#Instructions ONE_CAMERA_EV

    Command("Cmd_system_03", [INT(65535), INT(241), 'system.FC_OneCamEV_CameraSwing'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17670
    set_current_function("Init")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = ['t_npc_m5100', UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = ['t_mon_m5100', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_m5100'])
    CallFunction("map_load_mons_table", ['t_mon_m5100'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x176a3
    set_current_function("Reinit")
    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2854), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(2854), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2855), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunction("map_set_heal_obj", ['HealObj00', INT(0), INT(2854), INT(0)])
    CallFunction("set_flag", [INT(2854)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(1), INT(2855), INT(0)])
    CallFunction("Tbox_SET", [])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1772d
    set_current_function("TK_npc_setting_JED")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_JED

    CallFunction("chr_face", [INT(65534), '#E_8#M_2#B_0'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17751
    set_current_function("Tbox_SET")
#Instructions Tbox_SET

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1775a
    set_current_function("EV_03A_00_00")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(700), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-261.8699951171875), UNDEF(0x0), FLOAT(102.41299438476562), UNDEF(0x0), FLOAT(-291.637939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.959999084472656), UNDEF(0x0), FLOAT(-41.31999206542969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(76.6519775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_13a3', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_041b', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0502', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr5511', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr5502', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr5504', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0512', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr5540', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr5501a', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr0503a', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5500b', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr0510b', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vplane000', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55241', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_E#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_E#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), FLOAT(-213.71295166015625), UNDEF(0x0), FLOAT(114.47897338867188), UNDEF(0x0), FLOAT(-336.2860107421875), UNDEF(0x0), FLOAT(344.8089599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-214.4239501953125), UNDEF(0x0), FLOAT(114.47897338867188), UNDEF(0x0), FLOAT(-336.2689208984375), UNDEF(0x0), FLOAT(352.27490234375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-215.7559814453125), UNDEF(0x0), FLOAT(114.47897338867188), UNDEF(0x0), FLOAT(-337.0699462890625), UNDEF(0x0), FLOAT(342.450927734375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-215.324951171875), UNDEF(0x0), FLOAT(114.47897338867188), UNDEF(0x0), FLOAT(-337.4749755859375), UNDEF(0x0), FLOAT(345.7069091796875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-215.0799560546875), UNDEF(0x0), FLOAT(114.47897338867188), UNDEF(0x0), FLOAT(-336.6849365234375), UNDEF(0x0), FLOAT(343.697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-212.01898193359375), UNDEF(0x0), FLOAT(110.10498046875), UNDEF(0x0), FLOAT(-339.387939453125), UNDEF(0x0), FLOAT(237.14300537109375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), FLOAT(-240.06097412109375), UNDEF(0x0), FLOAT(58.65599060058594), UNDEF(0x0), FLOAT(-240.47198486328125), UNDEF(0x0), FLOAT(178.7239990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), FLOAT(-234.41497802734375), UNDEF(0x0), FLOAT(58.53999328613281), UNDEF(0x0), FLOAT(-239.77996826171875), UNDEF(0x0), FLOAT(161.46697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-170.18695068359375), UNDEF(0x0), FLOAT(28.370994567871094), UNDEF(0x0), FLOAT(-295.554931640625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-170.7509765625), UNDEF(0x0), FLOAT(28.410995483398438), UNDEF(0x0), FLOAT(-294.8218994140625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-167.719970703125), UNDEF(0x0), FLOAT(28.490997314453125), UNDEF(0x0), FLOAT(-293.2969970703125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-166.63494873046875), UNDEF(0x0), FLOAT(28.429000854492188), UNDEF(0x0), FLOAT(-294.73095703125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-164.25396728515625), UNDEF(0x0), FLOAT(28.430999755859375), UNDEF(0x0), FLOAT(-294.8349609375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-164.89495849609375), UNDEF(0x0), FLOAT(28.46099853515625), UNDEF(0x0), FLOAT(-294.1429443359375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-167.208984375), UNDEF(0x0), FLOAT(28.40399932861328), UNDEF(0x0), FLOAT(-295.2698974609375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-166.18499755859375), UNDEF(0x0), FLOAT(28.3699951171875), UNDEF(0x0), FLOAT(-295.9639892578125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-167.02996826171875), UNDEF(0x0), FLOAT(28.466995239257812), UNDEF(0x0), FLOAT(-293.8909912109375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-165.06195068359375), UNDEF(0x0), FLOAT(28.393997192382812), UNDEF(0x0), FLOAT(-295.615966796875), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-165.678955078125), UNDEF(0x0), FLOAT(28.34600067138672), UNDEF(0x0), FLOAT(-296.4129638671875), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-167.5469970703125), UNDEF(0x0), FLOAT(28.33300018310547), UNDEF(0x0), FLOAT(-296.5009765625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(45100), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'July 11th, 6:05PM', UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(80.9329833984375), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(429), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-266.25390625), UNDEF(0x0), FLOAT(69.40399169921875), UNDEF(0x0), FLOAT(-310.8719482421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-162.29400634765625), UNDEF(0x0), FLOAT(30.06999969482422), UNDEF(0x0), FLOAT(-283.27099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-258.472900390625), UNDEF(0x0), FLOAT(52.00299072265625), UNDEF(0x0), FLOAT(-331.4049072265625), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-176.15496826171875), UNDEF(0x0), FLOAT(28.404998779296875), UNDEF(0x0), FLOAT(-295.552978515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-176.35699462890625), UNDEF(0x0), FLOAT(28.44499969482422), UNDEF(0x0), FLOAT(-294.8199462890625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-174.19696044921875), UNDEF(0x0), FLOAT(28.490997314453125), UNDEF(0x0), FLOAT(-293.294921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-173.72998046875), UNDEF(0x0), FLOAT(28.425994873046875), UNDEF(0x0), FLOAT(-294.7279052734375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-172.2259521484375), UNDEF(0x0), FLOAT(28.40899658203125), UNDEF(0x0), FLOAT(-294.8330078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-172.48699951171875), UNDEF(0x0), FLOAT(28.44499969482422), UNDEF(0x0), FLOAT(-294.1409912109375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-174.00897216796875), UNDEF(0x0), FLOAT(28.40099334716797), UNDEF(0x0), FLOAT(-295.2679443359375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-173.33697509765625), UNDEF(0x0), FLOAT(28.363998413085938), UNDEF(0x0), FLOAT(-295.9619140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-173.60699462890625), UNDEF(0x0), FLOAT(28.468994140625), UNDEF(0x0), FLOAT(-293.888916015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-172.73095703125), UNDEF(0x0), FLOAT(28.376998901367188), UNDEF(0x0), FLOAT(-295.614013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-173.02398681640625), UNDEF(0x0), FLOAT(28.342994689941406), UNDEF(0x0), FLOAT(-296.4158935546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-174.16595458984375), UNDEF(0x0), FLOAT(28.343994140625), UNDEF(0x0), FLOAT(-296.4989013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(40), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(40), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(40), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(40), UNDEF(0x0), INT(-50), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'pvis_m5100', UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-173.93096923828125), UNDEF(0x0), FLOAT(29.8699951171875), UNDEF(0x0), FLOAT(-294.012939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.273998260498047), UNDEF(0x0), FLOAT(146.573974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.214999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(40309), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Tourist', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_E#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37301), UNDEF(0x0), 'Whoooa. Is that Longlai Pubu?!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianF', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Tourist', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37302), UNDEF(0x0), "Incredible... It's easy to see why it's one of the", UNDEF(0x0), INT(10), UNDEF(0x0), 'hundred wonders of the Republic.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-176.35498046875), UNDEF(0x0), FLOAT(29.736000061035156), UNDEF(0x0), FLOAT(-295.2139892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.92599868774414), UNDEF(0x0), FLOAT(-119.10598754882812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7919998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeBye', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37303), UNDEF(0x0), "Remember, everyone! We'll only be here for twenty", UNDEF(0x0), INT(10), UNDEF(0x0), 'minutes!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(40307), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5152), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37304), UNDEF(0x0), 'We will be returning to Longlai before 7:00PM,', UNDEF(0x0), INT(10), UNDEF(0x0), "so make sure you're ready to go.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachE09kmo17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv42005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachE09kmo17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv42005', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-205.3399658203125), UNDEF(0x0), FLOAT(27.65899658203125), UNDEF(0x0), FLOAT(-303.345947265625), UNDEF(0x0), FLOAT(281.345947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-206.449951171875), UNDEF(0x0), FLOAT(27.660995483398438), UNDEF(0x0), FLOAT(-301.302978515625), UNDEF(0x0), FLOAT(277.2529296875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-209.66900634765625), UNDEF(0x0), FLOAT(27.722999572753906), UNDEF(0x0), FLOAT(-304.8369140625), UNDEF(0x0), FLOAT(280.8619384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-208.21099853515625), UNDEF(0x0), FLOAT(27.625999450683594), UNDEF(0x0), FLOAT(-306.9149169921875), UNDEF(0x0), FLOAT(281.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-209.4599609375), UNDEF(0x0), FLOAT(27.729995727539062), UNDEF(0x0), FLOAT(-302.701904296875), UNDEF(0x0), FLOAT(297.242919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-209.41796875), UNDEF(0x0), FLOAT(27.746994018554688), UNDEF(0x0), FLOAT(-301.9619140625), UNDEF(0x0), FLOAT(238.37298583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-208.44195556640625), UNDEF(0x0), FLOAT(27.620994567871094), UNDEF(0x0), FLOAT(-307.669921875), UNDEF(0x0), FLOAT(281.8739013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-208.7449951171875), UNDEF(0x0), FLOAT(27.641998291015625), UNDEF(0x0), FLOAT(-298.3289794921875), UNDEF(0x0), FLOAT(108.68798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-209.71099853515625), UNDEF(0x0), FLOAT(27.717994689941406), UNDEF(0x0), FLOAT(-305.429931640625), UNDEF(0x0), FLOAT(280.8609619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-206.30999755859375), UNDEF(0x0), FLOAT(27.695999145507812), UNDEF(0x0), FLOAT(-299.02197265625), UNDEF(0x0), FLOAT(292.3099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-208.906005859375), UNDEF(0x0), FLOAT(27.63800048828125), UNDEF(0x0), FLOAT(-297.85400390625), UNDEF(0x0), FLOAT(108.57498168945312), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-208.98095703125), UNDEF(0x0), FLOAT(27.625999450683594), UNDEF(0x0), FLOAT(-295.513916015625), UNDEF(0x0), FLOAT(304.8389892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKaiwa', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_0#M[#70s5+2ABA5+2AABA5+2ABAAA5+2ABAAAA#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_4#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40306), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(40302), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-209.2509765625), UNDEF(0x0), FLOAT(30.94300079345703), UNDEF(0x0), FLOAT(-304.0589599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-195.7469482421875), UNDEF(0x0), FLOAT(28.68499755859375), UNDEF(0x0), FLOAT(-308.7349853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-208.40899658203125), UNDEF(0x0), FLOAT(28.71099853515625), UNDEF(0x0), FLOAT(-302.10498046875), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-209.51800537109375), UNDEF(0x0), FLOAT(29.04999542236328), UNDEF(0x0), FLOAT(-302.2889404296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.743000030517578), UNDEF(0x0), FLOAT(-66.96099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9019999504089355), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(65.31698608398438), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(90.10598754882812), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'Tourist', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40303), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37305), UNDEF(0x0), 'Hey, is the launch happening over this direction?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40304), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'Tourist', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40304), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37306), UNDEF(0x0), "Yeah, from Zeku Space Base, right? It's really close to", UNDEF(0x0), INT(10), UNDEF(0x0), "Longlai, isn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-206.48895263671875), UNDEF(0x0), FLOAT(28.738998413085938), UNDEF(0x0), FLOAT(-301.2579345703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.296998977661133), UNDEF(0x0), FLOAT(71.8389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.917999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv42010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv42010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-208.98095703125), UNDEF(0x0), FLOAT(27.625999450683594), UNDEF(0x0), FLOAT(-295.513916015625), UNDEF(0x0), FLOAT(205.73895263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-208.864990234375), UNDEF(0x0), FLOAT(27.620994567871094), UNDEF(0x0), FLOAT(-307.575927734375), UNDEF(0x0), FLOAT(12.5469970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(37.05499267578125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(37.05400085449219), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(12.539997100830078), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40304), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtama', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E[G]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37307), UNDEF(0x0), "Well, I wouldn't say it's close exactly. It's quite deep", UNDEF(0x0), INT(10), UNDEF(0x0), 'into the mountain range.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37308), UNDEF(0x0), "Especially since we're in the foothills now. From here,", UNDEF(0x0), INT(10), UNDEF(0x0), 'the shortest route would be the southeast mountain', UNDEF(0x0), INT(10), UNDEF(0x0), 'pass...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-208.38995361328125), UNDEF(0x0), FLOAT(28.769996643066406), UNDEF(0x0), FLOAT(-298.072998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2170000076293945), UNDEF(0x0), FLOAT(-36.08099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'Tourist', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40310), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37309), UNDEF(0x0), 'Then can you take us there tomorrow?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'Tourist', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40306), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37310), UNDEF(0x0), 'Me, too! I wanna see the rocket from up close!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(321.1639404296875), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAtamakaki', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37311), UNDEF(0x0), 'Ah, that might be difficult...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-205.48297119140625), UNDEF(0x0), FLOAT(29.144996643066406), UNDEF(0x0), FLOAT(-303.4149169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.136999130249023), UNDEF(0x0), FLOAT(-161.6009521484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.489999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5152), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37312), UNDEF(0x0), 'Sorry, folks, but no can do. The mountain path has', UNDEF(0x0), INT(10), UNDEF(0x0), 'been closed by the authorities.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(5152), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5152), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37313), UNDEF(0x0), 'And seeing as there are also quite a few monsters', UNDEF(0x0), INT(10), UNDEF(0x0), "about, I'm afraid you'll have to give up on the idea.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40303), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37314), UNDEF(0x0), 'Ugh. Bummer!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40310), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37315), UNDEF(0x0), "If it's a government lockdown, then it's probably for", UNDEF(0x0), INT(10), UNDEF(0x0), 'our own safety. But still...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-206.458984375), UNDEF(0x0), FLOAT(28.83899688720703), UNDEF(0x0), FLOAT(-301.3399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.942996978759766), UNDEF(0x0), FLOAT(112.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4140000343322754), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.66299819946289), UNDEF(0x0), FLOAT(116.72000122070312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-209.54400634765625), UNDEF(0x0), FLOAT(27.717994689941406), UNDEF(0x0), FLOAT(-305.5570068359375), UNDEF(0x0), FLOAT(37.05400085449219), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37316), UNDEF(0x0), "Don't worry, everyone!", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40303), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37317), UNDEF(0x0), "You'll be able to see the rocket launch very clearly", UNDEF(0x0), INT(10), UNDEF(0x0), 'from the streets of Longlai!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40309), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E[332]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37318), UNDEF(0x0), "I've even seen both of the previous launches myself—", UNDEF(0x0), INT(10), UNDEF(0x0), 'with my own two eyes!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-207.906005859375), UNDEF(0x0), FLOAT(28.81800079345703), UNDEF(0x0), FLOAT(-303.7989501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0169992446899414), UNDEF(0x0), FLOAT(-157.47998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.215999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-206.30999755859375), UNDEF(0x0), FLOAT(27.71599578857422), UNDEF(0x0), FLOAT(-299.02197265625), UNDEF(0x0), FLOAT(185.406005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-208.01397705078125), UNDEF(0x0), FLOAT(27.792999267578125), UNDEF(0x0), FLOAT(-296.8428955078125), UNDEF(0x0), FLOAT(167.802978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#L_0#G[2]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_E#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37319), UNDEF(0x0), 'You have?!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37320), UNDEF(0x0), 'Tell us, where can we get the best views?!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5301), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37321), UNDEF(0x0), 'Heehee. When we return, you can hire me to take', UNDEF(0x0), INT(10), UNDEF(0x0), 'you to all the secret spots!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-205.13397216796875), UNDEF(0x0), FLOAT(28.940994262695312), UNDEF(0x0), FLOAT(-303.2119140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.502998352050781), UNDEF(0x0), FLOAT(138.8399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2739992141723633), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-205.21600341796875), UNDEF(0x0), FLOAT(28.940994262695312), UNDEF(0x0), FLOAT(-303.282958984375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(40304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), '#L_0#G[2]#M[#60sB454B4454B454B45444#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKaiwa', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), '#E[9]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5152), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37322), UNDEF(0x0), 'You sure are a keen businessman.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), '#E[#70s110]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(10), UNDEF(0x0), INT(80), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-205.06597900390625), UNDEF(0x0), FLOAT(29.16199493408203), UNDEF(0x0), FLOAT(-303.0159912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.725997924804688), UNDEF(0x0), FLOAT(77.65399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8220000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9699997901916504), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5152), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37323), UNDEF(0x0), "Gotta say, I'm glad this town's got a good view of the", UNDEF(0x0), INT(10), UNDEF(0x0), "launch. It'll make it easier for us bracers to keep", UNDEF(0x0), INT(10), UNDEF(0x0), 'everyone safe.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachE09kmo17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachE09kmo17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-169.94696044921875), UNDEF(0x0), FLOAT(28.4219970703125), UNDEF(0x0), FLOAT(-294.697998046875), UNDEF(0x0), FLOAT(268.7579345703125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-169.9649658203125), UNDEF(0x0), FLOAT(28.454994201660156), UNDEF(0x0), FLOAT(-293.9449462890625), UNDEF(0x0), FLOAT(266.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-172.56097412109375), UNDEF(0x0), FLOAT(28.383995056152344), UNDEF(0x0), FLOAT(-295.4349365234375), UNDEF(0x0), FLOAT(63.36399841308594), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-171.71197509765625), UNDEF(0x0), FLOAT(28.33899688720703), UNDEF(0x0), FLOAT(-296.39697265625), UNDEF(0x0), FLOAT(30.117996215820312), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-173.7659912109375), UNDEF(0x0), FLOAT(28.409996032714844), UNDEF(0x0), FLOAT(-295.0469970703125), UNDEF(0x0), FLOAT(80.34698486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-173.406005859375), UNDEF(0x0), FLOAT(28.440994262695312), UNDEF(0x0), FLOAT(-294.3759765625), UNDEF(0x0), FLOAT(90.10598754882812), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-171.5260009765625), UNDEF(0x0), FLOAT(28.304000854492188), UNDEF(0x0), FLOAT(-297.199951171875), UNDEF(0x0), FLOAT(30.125999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-172.03594970703125), UNDEF(0x0), FLOAT(28.47899627685547), UNDEF(0x0), FLOAT(-293.4239501953125), UNDEF(0x0), FLOAT(121.9949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-172.81597900390625), UNDEF(0x0), FLOAT(28.354995727539062), UNDEF(0x0), FLOAT(-296.126953125), UNDEF(0x0), FLOAT(63.36299133300781), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-172.50799560546875), UNDEF(0x0), FLOAT(28.46399688720703), UNDEF(0x0), FLOAT(-293.781005859375), UNDEF(0x0), FLOAT(96.2509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-172.3079833984375), UNDEF(0x0), FLOAT(28.50799560546875), UNDEF(0x0), FLOAT(-292.907958984375), UNDEF(0x0), FLOAT(113.71499633789062), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-172.02197265625), UNDEF(0x0), FLOAT(28.56999969482422), UNDEF(0x0), FLOAT(-291.69189453125), UNDEF(0x0), FLOAT(142.27197265625), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(20), UNDEF(0x0), INT(-70), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(20), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-171.53997802734375), UNDEF(0x0), FLOAT(29.367996215820312), UNDEF(0x0), FLOAT(-295.044921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-167.10894775390625), UNDEF(0x0), FLOAT(29.383995056152344), UNDEF(0x0), FLOAT(-299.700927734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-171.135986328125), UNDEF(0x0), FLOAT(29.332000732421875), UNDEF(0x0), FLOAT(-294.7069091796875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s00+50]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(89.08697509765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(86.406982421875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E[#70s10]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(5301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E[#70s10]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-166.26898193359375), UNDEF(0x0), FLOAT(28.474998474121094), UNDEF(0x0), FLOAT(-293.885009765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-166.14794921875), UNDEF(0x0), FLOAT(28.44300079345703), UNDEF(0x0), FLOAT(-294.6090087890625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-103.19598388671875), UNDEF(0x0), FLOAT(28.91899871826172), UNDEF(0x0), FLOAT(-289.260986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.050994873046875), UNDEF(0x0), FLOAT(81.75299072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.555999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.03899383544922), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(98), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82205', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(99), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82205', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(98), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), INT(99), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-100.458984375), UNDEF(0x0), FLOAT(27.912994384765625), UNDEF(0x0), FLOAT(-290.2889404296875), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-100.95797729492188), UNDEF(0x0), FLOAT(27.910995483398438), UNDEF(0x0), FLOAT(-289.7509765625), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-102.718994140625), UNDEF(0x0), FLOAT(28.03399658203125), UNDEF(0x0), FLOAT(-292.0369873046875), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-101.37399291992188), UNDEF(0x0), FLOAT(27.98199462890625), UNDEF(0x0), FLOAT(-291.6689453125), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-103.906982421875), UNDEF(0x0), FLOAT(28.08300018310547), UNDEF(0x0), FLOAT(-292.927001953125), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-103.9749755859375), UNDEF(0x0), FLOAT(28.070999145507812), UNDEF(0x0), FLOAT(-292.1689453125), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-100.6829833984375), UNDEF(0x0), FLOAT(27.961997985839844), UNDEF(0x0), FLOAT(-291.6729736328125), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-101.89700317382812), UNDEF(0x0), FLOAT(27.95800018310547), UNDEF(0x0), FLOAT(-290.367919921875), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-102.55099487304688), UNDEF(0x0), FLOAT(28.050994873046875), UNDEF(0x0), FLOAT(-292.7550048828125), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-102.198974609375), UNDEF(0x0), FLOAT(27.986000061035156), UNDEF(0x0), FLOAT(-291.0029296875), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-102.510986328125), UNDEF(0x0), FLOAT(27.969993591308594), UNDEF(0x0), FLOAT(-290.1639404296875), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-103.36697387695312), UNDEF(0x0), FLOAT(28.024993896484375), UNDEF(0x0), FLOAT(-291.1259765625), UNDEF(0x0), FLOAT(53.06700134277344), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), FLOAT(-77.89797973632812), UNDEF(0x0), FLOAT(29.66199493408203), UNDEF(0x0), FLOAT(-275.242919921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), FLOAT(-78.39700317382812), UNDEF(0x0), FLOAT(29.62999725341797), UNDEF(0x0), FLOAT(-274.7049560546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-80.15798950195312), UNDEF(0x0), FLOAT(29.282997131347656), UNDEF(0x0), FLOAT(-276.990966796875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-78.81298828125), UNDEF(0x0), FLOAT(29.493995666503906), UNDEF(0x0), FLOAT(-276.6229248046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-81.34597778320312), UNDEF(0x0), FLOAT(29.083999633789062), UNDEF(0x0), FLOAT(-277.8809814453125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-81.41400146484375), UNDEF(0x0), FLOAT(29.115997314453125), UNDEF(0x0), FLOAT(-277.1229248046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-78.12197875976562), UNDEF(0x0), FLOAT(29.597999572753906), UNDEF(0x0), FLOAT(-276.626953125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-79.33599853515625), UNDEF(0x0), FLOAT(29.47899627685547), UNDEF(0x0), FLOAT(-275.3218994140625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-79.989990234375), UNDEF(0x0), FLOAT(29.29199981689453), UNDEF(0x0), FLOAT(-277.708984375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-79.63699340820312), UNDEF(0x0), FLOAT(29.402000427246094), UNDEF(0x0), FLOAT(-275.9569091796875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-79.948974609375), UNDEF(0x0), FLOAT(29.419998168945312), UNDEF(0x0), FLOAT(-275.117919921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-80.80499267578125), UNDEF(0x0), FLOAT(29.255996704101562), UNDEF(0x0), FLOAT(-276.0799560546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(40651), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-234.5689697265625), UNDEF(0x0), FLOAT(60.99699401855469), UNDEF(0x0), FLOAT(-243.136962890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-227.31695556640625), UNDEF(0x0), FLOAT(63.31298828125), UNDEF(0x0), FLOAT(-230.77099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-237.448974609375), UNDEF(0x0), FLOAT(63.37599182128906), UNDEF(0x0), FLOAT(-240.9229736328125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(40651), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5301), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(98), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82210', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(99), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82210', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41580), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41581), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(40651), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41580), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41581), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41243), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-236.376953125), UNDEF(0x0), FLOAT(63.98199462890625), UNDEF(0x0), FLOAT(-240.26800537109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.229999542236328), UNDEF(0x0), FLOAT(-68.39398193359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.698999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(502), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37324), UNDEF(0x0), '<C1>All right. Everyone in one piece?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37325), UNDEF(0x0), '<C1>Hard to believe that little detour cost us the', UNDEF(0x0), INT(10), UNDEF(0x0), 'whole day!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'test', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), INT(99), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(99), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(98), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(98), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(98), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41451), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'Head', UNDEF(0x0), INT(-40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'Head', UNDEF(0x0), INT(-40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-220.031005859375), UNDEF(0x0), FLOAT(98.14199829101562), UNDEF(0x0), FLOAT(-336.9599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-238.7239990234375), UNDEF(0x0), FLOAT(62.20799255371094), UNDEF(0x0), FLOAT(-233.5570068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-215.83099365234375), UNDEF(0x0), FLOAT(108.16799926757812), UNDEF(0x0), FLOAT(-336.114990234375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(80.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(40653), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-215.39398193359375), UNDEF(0x0), FLOAT(115.7969970703125), UNDEF(0x0), FLOAT(-337.0179443359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.863998413085938), UNDEF(0x0), FLOAT(-177.54296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.352999687194824), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeBye', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37326), UNDEF(0x0), 'See ya around, everyone!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeByeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(151), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37327), UNDEF(0x0), "It's up to you guys, now. Do me a favor and see it", UNDEF(0x0), INT(10), UNDEF(0x0), 'through to the end.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(152), UNDEF(0x0), '<#E[1#130w0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37328), UNDEF(0x0), 'If the need arises, you can still contact us through the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Garten. May the Goddess protect you.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-214.00897216796875), UNDEF(0x0), FLOAT(115.96697998046875), UNDEF(0x0), FLOAT(-336.4329833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.183998107910156), UNDEF(0x0), FLOAT(144.7769775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.594999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(108), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(108), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37329), UNDEF(0x0), 'And may Arusha guide you. Stay safe, Fie. Everyone.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37330), UNDEF(0x0), 'Later, Crow! Rean! You gents and I will have to do', UNDEF(0x0), INT(10), UNDEF(0x0), 'lunch and talk movies sometime!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(40653), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-238.38800048828125), UNDEF(0x0), FLOAT(64.343994140625), UNDEF(0x0), FLOAT(-240.6629638671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.015998840332031), UNDEF(0x0), FLOAT(57.5369873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.155998229980469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.179999828338623), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(1.2100000381469727), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37331), UNDEF(0x0), "All right. It's a deal.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37332), UNDEF(0x0), 'Looking forward to it. You two stay safe till then,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you hear?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(40653), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-214.6409912109375), UNDEF(0x0), FLOAT(115.59597778320312), UNDEF(0x0), FLOAT(-336.596923828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-217.71295166015625), UNDEF(0x0), FLOAT(114.2869873046875), UNDEF(0x0), FLOAT(-333.3909912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-214.84796142578125), UNDEF(0x0), FLOAT(115.656982421875), UNDEF(0x0), FLOAT(-336.73291015625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37333), UNDEF(0x0), "<KR><C1>Right. From the look of it, you're headed to a pretty", UNDEF(0x0), INT(10), UNDEF(0x0), 'harsh place.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37334), UNDEF(0x0), "<K><C1>Please be careful, everyone. We'll do what we can to", UNDEF(0x0), INT(10), UNDEF(0x0), 'support everyone in the Garten, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37335), UNDEF(0x0), '<KR><C1>Oh, Mint! Please give everyone back at Thors an', UNDEF(0x0), INT(10), UNDEF(0x0), 'update for us.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E[33333332]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37336), UNDEF(0x0), 'Yup, sure will!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(40653), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-235.91497802734375), UNDEF(0x0), FLOAT(133.07196044921875), UNDEF(0x0), FLOAT(-505.822998046875), UNDEF(0x0), FLOAT(183.8179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'Head', UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'Head', UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-237.27496337890625), UNDEF(0x0), FLOAT(65.47000122070312), UNDEF(0x0), FLOAT(-244.03497314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.350997924804688), UNDEF(0x0), FLOAT(-179.3609619140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.305999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.064998626708984), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(40654), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-237.65899658203125), UNDEF(0x0), FLOAT(64.08999633789062), UNDEF(0x0), FLOAT(-240.26397705078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.289997100830078), UNDEF(0x0), FLOAT(38.5989990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.168998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.179999828338623), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37337), UNDEF(0x0), "Seems like tomorrow's going to be a big day for", UNDEF(0x0), INT(10), UNDEF(0x0), 'them, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(1.2100000381469727), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37338), UNDEF(0x0), 'The Dominions, the Elsaim crew... Almost seems', UNDEF(0x0), INT(10), UNDEF(0x0), 'like everyone in that group has their own agenda.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37339), UNDEF(0x0), "Heck, Heiyue, too. Though I guess they're all trying", UNDEF(0x0), INT(10), UNDEF(0x0), "to get ahead of the Presidential Office. They've got", UNDEF(0x0), INT(10), UNDEF(0x0), 'that in common at least.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37340), UNDEF(0x0), "Yeah. The same could be said of Arkride and Kevin's", UNDEF(0x0), INT(10), UNDEF(0x0), 'groups.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_A#M_2#B[3]#H[1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37341), UNDEF(0x0), '<KR>Umm... You two?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E[9]#M_2#B_0#H[1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37342), UNDEF(0x0), "<KR>We'd be more than happy to join in on your serious", UNDEF(0x0), INT(10), UNDEF(0x0), 'conversation...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B[7]#H[1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37343), UNDEF(0x0), "<K>But in these circumstances, it's really hard for us to", UNDEF(0x0), INT(10), UNDEF(0x0), 'concentrate.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55241', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.8039999008178711), UNDEF(0x0), FLOAT(0.31999993324279785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1889999508857727), UNDEF(0x0), FLOAT(0.8869998455047607), UNDEF(0x0), FLOAT(1.234999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.056999996304512024), UNDEF(0x0), FLOAT(1.1059999465942383), UNDEF(0x0), FLOAT(0.28999996185302734), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[#60s98]#M_A#B[#60s07]', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.017999999225139618), UNDEF(0x0), FLOAT(1.1770000457763672), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.049999237060547), UNDEF(0x0), FLOAT(-145.595947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1039996147155762), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.05499999225139618), UNDEF(0x0), FLOAT(1.1770000457763672), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[G]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37344), UNDEF(0x0), "Sorry. I wouldn't have been able to carry you in the", UNDEF(0x0), INT(10), UNDEF(0x0), "Soldat's hands safely.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37345), UNDEF(0x0), "It's fine. It was an emergency.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#L[17]#G[4]#M_2#B_0#H[0]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37346), UNDEF(0x0), 'Though now that I think of it, I could have just', UNDEF(0x0), INT(10), UNDEF(0x0), 'ridden on Claiomh Solais...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.046999990940093994), UNDEF(0x0), FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.087997436523438), UNDEF(0x0), FLOAT(156.531005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.114999771118164), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[P]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37347), UNDEF(0x0), 'Guess we better hurry and let you gals outta', UNDEF(0x0), INT(10), UNDEF(0x0), 'here, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#L[3]#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37348), UNDEF(0x0), 'Hey! Come on, Crow! At least act a little', UNDEF(0x0), INT(10), UNDEF(0x0), 'embarrassed!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(98), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(99), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82245', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(187), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82245', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-235.3759765625), UNDEF(0x0), FLOAT(27.759994506835938), UNDEF(0x0), FLOAT(-252.84698486328125), UNDEF(0x0), FLOAT(35.32398986816406), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-235.126953125), UNDEF(0x0), FLOAT(27.79999542236328), UNDEF(0x0), FLOAT(-251.7259521484375), UNDEF(0x0), FLOAT(150.69500732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-231.7760009765625), UNDEF(0x0), FLOAT(27.82799530029297), UNDEF(0x0), FLOAT(-253.30096435546875), UNDEF(0x0), FLOAT(80.89999389648438), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-232.01800537109375), UNDEF(0x0), FLOAT(27.784996032714844), UNDEF(0x0), FLOAT(-254.35498046875), UNDEF(0x0), FLOAT(138.74896240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-234.2039794921875), UNDEF(0x0), FLOAT(27.78399658203125), UNDEF(0x0), FLOAT(-252.48199462890625), UNDEF(0x0), FLOAT(339.18896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0), FLOAT(-235.699951171875), UNDEF(0x0), FLOAT(27.82599639892578), UNDEF(0x0), FLOAT(-250.95098876953125), UNDEF(0x0), FLOAT(145.469970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(98), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(99), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_0#B_0#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(98), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(98), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-238.34698486328125), UNDEF(0x0), FLOAT(32.813995361328125), UNDEF(0x0), FLOAT(-255.656982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-225.95098876953125), UNDEF(0x0), FLOAT(28.79999542236328), UNDEF(0x0), FLOAT(-265.739013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-234.447998046875), UNDEF(0x0), FLOAT(28.758995056152344), UNDEF(0x0), FLOAT(-252.093994140625), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_4034', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82246', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(187), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82246', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(187), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(98), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(47.9169921875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-235.32000732421875), UNDEF(0x0), FLOAT(29.089996337890625), UNDEF(0x0), FLOAT(-252.781005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.327999114990234), UNDEF(0x0), FLOAT(-133.3089599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8379993438720703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[#70s98]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37349), UNDEF(0x0), "We'll be lucky if we're not discovered until morning.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[#70s10]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(161.626953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37350), UNDEF(0x0), "W-We'll probably be fine. I'm sure the CID", UNDEF(0x0), INT(10), UNDEF(0x0), 'and Republican Army have their hands full.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37351), UNDEF(0x0), 'Had we flown straight toward the space base,', UNDEF(0x0), INT(10), UNDEF(0x0), "we'd probably have been discovered and", UNDEF(0x0), INT(10), UNDEF(0x0), 'captured immediately...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-231.906982421875), UNDEF(0x0), FLOAT(29.28099822998047), UNDEF(0x0), FLOAT(-253.760986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.991996765136719), UNDEF(0x0), FLOAT(164.33099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5289998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(297.06494140625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(297.10400390625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37352), UNDEF(0x0), "Yep. Though it doesn't look like there's any", UNDEF(0x0), INT(10), UNDEF(0x0), 'surveillance.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(63), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(63), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(63), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(105.14999389648438), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(120.04998779296875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37353), UNDEF(0x0), "I've been feeling on edge since yesterday.", UNDEF(0x0), INT(10), UNDEF(0x0), "Why don't we hurry over to Longlai early", UNDEF(0x0), INT(10), UNDEF(0x0), 'so we can take a load off?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37354), UNDEF(0x0), 'Probably gonna be pretty packed. You did make the', UNDEF(0x0), INT(10), UNDEF(0x0), 'arrangements with them, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-235.3699951171875), UNDEF(0x0), FLOAT(29.09099578857422), UNDEF(0x0), FLOAT(-252.82196044921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.431999206542969), UNDEF(0x0), FLOAT(-86.948974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.68699836730957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[#70s10]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37355), UNDEF(0x0), 'Yeah, but it was so last minute, I felt bad', UNDEF(0x0), INT(10), UNDEF(0x0), 'for springing it on them out of the blue.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37356), UNDEF(0x0), 'If I recall correctly, you and your family came here for', UNDEF(0x0), INT(10), UNDEF(0x0), 'a trip early last year, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(206.43798828125), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37357), UNDEF(0x0), "Oh, Rean. Doesn't your family's Phoenix Wings inn", UNDEF(0x0), INT(10), UNDEF(0x0), 'have a connection with a place here in Calvard?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-235.3389892578125), UNDEF(0x0), FLOAT(29.294998168945312), UNDEF(0x0), FLOAT(-252.89898681640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.247997283935547), UNDEF(0x0), FLOAT(-124.10897827148438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3439998626708984), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[#70s10]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[11111110]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37358), UNDEF(0x0), "That's right. It's the most famous hot springs inn in", UNDEF(0x0), INT(10), UNDEF(0x0), 'Longlai—Hekizanro.', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[#70s110]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(5), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03A_00_00

    CallFunction("EVENT_BEGIN", [INT(700)])
    CallFunction("camera_lookat", [FLOAT(-261.8699951171875), FLOAT(102.41299438476562), FLOAT(-291.637939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-26.959999084472656), FLOAT(-41.31999206542969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(76.6519775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_13a3'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_041b', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(108), '', '', INT(0)])
    CallFunction("chr_create", [INT(138), '', '', INT(0)])
    CallFunction("chr_create", [INT(151), '', '', INT(0)])
    CallFunction("chr_create", [INT(152), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(183), '', '', INT(0)])
    CallFunction("chr_create", [INT(187), '', '', INT(0)])
    CallFunction("chr_create", [INT(5301), '', '', INT(0)])
    CallFunction("chr_create", [INT(5152), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0502', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr5511', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr5502', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr5504', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0512', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr5540', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr5501a', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr0503a', '', INT(0)])
    CallFunction("chr_create", [INT(40309), 'chr5500b', '', INT(0)])
    CallFunction("chr_create", [INT(40310), 'chr0510b', '', INT(0)])
    CallFunction("chr_create", [INT(98), '', '', INT(0)])
    CallFunction("chr_create", [INT(99), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vplane000', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(108), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(138), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(151), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(152), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(183), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(187), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5152), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40306), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40308), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40309), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40310), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(98), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(99), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55205', INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEv55205', INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEv55240', INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEv55240', INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEv55241', INT(0)])
    CallFunction("CHR_ERASE", [INT(22)])
    CallFunction("CHR_ERASE", [INT(169)])
    CallFunction("chr_set_wind_influence", [INT(20), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_wind_influence", [INT(21), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_wind_influence", [INT(22), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_wind_influence", [INT(63), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_wind_influence", [INT(169), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_flag", [INT(108), or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(138), or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(151), or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(152), or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(183), or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(40551), or1(or1(INT(2), INT(8)), INT(16))])
    CallFunction("chr_face", [INT(40301), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_E#M[H]#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_E#M_A#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_0#M_A#B_0'])
    CallFunction("chr_set_flag", [INT(98), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(99), or1(INT(8), INT(2))])
    CallFunction("chr_set_stealth", [INT(98), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(99), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(98), 'Head'])
    CallFunction("chr_create_joint_controller", [INT(99), 'Head'])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvUdegumiFLoop'])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvRyoteSiriLoop'])
    CallFunction("chr_set_flag", [INT(187), INT(2)])
    CallFunction("chr_create_joint_controller", [INT(98), 'world'])
    CallFunction("chr_create_joint_controller", [INT(99), 'world'])
    CallFunction("chr_set_joint_pos", [INT(98), 'world', INT(0), INT(1), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(99), 'world', INT(0), FLOAT(1.5), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(108), FLOAT(-213.71295166015625), FLOAT(114.47897338867188), FLOAT(-336.2860107421875), FLOAT(344.8089599609375)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-214.4239501953125), FLOAT(114.47897338867188), FLOAT(-336.2689208984375), FLOAT(352.27490234375)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-215.7559814453125), FLOAT(114.47897338867188), FLOAT(-337.0699462890625), FLOAT(342.450927734375)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-215.324951171875), FLOAT(114.47897338867188), FLOAT(-337.4749755859375), FLOAT(345.7069091796875)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-215.0799560546875), FLOAT(114.47897338867188), FLOAT(-336.6849365234375), FLOAT(343.697998046875)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-212.01898193359375), FLOAT(110.10498046875), FLOAT(-339.387939453125), FLOAT(237.14300537109375)])
    CallFunction("chr_set_pos", [INT(98), FLOAT(-240.06097412109375), FLOAT(58.65599060058594), FLOAT(-240.47198486328125), FLOAT(178.7239990234375)])
    CallFunction("chr_set_pos", [INT(99), FLOAT(-234.41497802734375), FLOAT(58.53999328613281), FLOAT(-239.77996826171875), FLOAT(161.46697998046875)])
    CallFunction("chr_set_pos", [INT(5152), FLOAT(-170.18695068359375), FLOAT(28.370994567871094), FLOAT(-295.554931640625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(5301), FLOAT(-170.7509765625), FLOAT(28.410995483398438), FLOAT(-294.8218994140625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-167.719970703125), FLOAT(28.490997314453125), FLOAT(-293.2969970703125), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-166.63494873046875), FLOAT(28.429000854492188), FLOAT(-294.73095703125), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-164.25396728515625), FLOAT(28.430999755859375), FLOAT(-294.8349609375), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-164.89495849609375), FLOAT(28.46099853515625), FLOAT(-294.1429443359375), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-167.208984375), FLOAT(28.40399932861328), FLOAT(-295.2698974609375), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-166.18499755859375), FLOAT(28.3699951171875), FLOAT(-295.9639892578125), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-167.02996826171875), FLOAT(28.466995239257812), FLOAT(-293.8909912109375), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-165.06195068359375), FLOAT(28.393997192382812), FLOAT(-295.615966796875), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-165.678955078125), FLOAT(28.34600067138672), FLOAT(-296.4129638671875), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-167.5469970703125), FLOAT(28.33300018310547), FLOAT(-296.5009765625), FLOAT(270.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(45100)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    Command("Cmd_text_0D", [INT(500), '11 de Julho, 18:05'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_distance", [FLOAT(80.9329833984375), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("SOUND_PLAY_BGM", [INT(429), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-266.25390625), FLOAT(69.40399169921875), FLOAT(-310.8719482421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-162.29400634765625), FLOAT(30.06999969482422), FLOAT(-283.27099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-258.472900390625), FLOAT(52.00299072265625), FLOAT(-331.4049072265625), INT(7), INT(2), INT(-1)])
    CallFunction("chr_move_to", [INT(5152), FLOAT(-176.15496826171875), FLOAT(28.404998779296875), FLOAT(-295.552978515625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5301), FLOAT(-176.35699462890625), FLOAT(28.44499969482422), FLOAT(-294.8199462890625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-174.19696044921875), FLOAT(28.490997314453125), FLOAT(-293.294921875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-173.72998046875), FLOAT(28.425994873046875), FLOAT(-294.7279052734375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-172.2259521484375), FLOAT(28.40899658203125), FLOAT(-294.8330078125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-172.48699951171875), FLOAT(28.44499969482422), FLOAT(-294.1409912109375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40305), FLOAT(-174.00897216796875), FLOAT(28.40099334716797), FLOAT(-295.2679443359375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40306), FLOAT(-173.33697509765625), FLOAT(28.363998413085938), FLOAT(-295.9619140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40307), FLOAT(-173.60699462890625), FLOAT(28.468994140625), FLOAT(-293.888916015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40308), FLOAT(-172.73095703125), FLOAT(28.376998901367188), FLOAT(-295.614013671875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40309), FLOAT(-173.02398681640625), FLOAT(28.342994689941406), FLOAT(-296.4158935546875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40310), FLOAT(-174.16595458984375), FLOAT(28.343994140625), FLOAT(-296.4989013671875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(5152), FLOAT(90.0), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("chr_set_move_end_turn", [INT(5301), FLOAT(90.0), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_61"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5152), LoadResult(0)])

    Label("Loc_61")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_62"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5301), LoadResult(0)])

    Label("Loc_62")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_63"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40301), LoadResult(0)])

    Label("Loc_63")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_64"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40302), LoadResult(0)])

    Label("Loc_64")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40303), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40304), LoadResult(0)])

    Label("Loc_66")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_67"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40305), LoadResult(0)])

    Label("Loc_67")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_68"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40306), LoadResult(0)])

    Label("Loc_68")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_69"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40307), LoadResult(0)])

    Label("Loc_69")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_70"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40308), LoadResult(0)])

    Label("Loc_70")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_71"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40309), LoadResult(0)])

    Label("Loc_71")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_72"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40310), LoadResult(0)])

    Label("Loc_72")

    CallFunction("chr_look_dir", [INT(40301), INT(40), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40302), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40303), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40304), INT(40), INT(5), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40305), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40306), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40307), INT(40), INT(10), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40308), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40309), INT(40), INT(-30), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40310), INT(40), INT(-50), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("ui_map_name_visual", [INT(0), 'pvis_m5100', INT(840), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-8.0), INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-173.93096923828125), FLOAT(29.8699951171875), FLOAT(-294.012939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.273998260498047), FLOAT(146.573974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.214999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(5301), INT(40302), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5152), INT(40309), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(40301), 'Turista'])
    Command("Cmd_text_06", [INT(40301), '<#E_E#M_4#B_0>', INT(11), INT(37301), 'Uooou. Aquilo é a Longlai Pubu?!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvSianF'])
    CallFunction("chr_set_display_name", [INT(40302), 'Turista'])
    Command("Cmd_text_06", [INT(40302), '<#L_0#G[2]#M_A#B_0>', INT(11), INT(37302), 'Incrível... É fácil ver por que é uma das', INT(10), 'cem maravilhas da República.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-176.35498046875), FLOAT(29.736000061035156), FLOAT(-295.2139892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.92599868774414), FLOAT(-119.10598754882812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7919998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvByeBye', INT(-1), INT(1), INT(64)])
    Command("Cmd_text_06", [INT(5301), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(37303), 'Lembrem-se, pessoal! Só ficaremos aqui por vinte', INT(10), 'minutos!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5152), INT(40307), FLOAT(0.5)])
    Command("SetAnimation", [INT(5152), INT(2), 'AniEvTeburiRyote'])
    Command("Cmd_text_06", [INT(5152), '<#E_0#M_0#B_0>', INT(11), INT(37304), 'Voltaremos para Longlai antes das 19:00,', INT(10), 'então certifiquem-se de estar prontos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_reset", [INT(5301), INT(0)])
    CallFunction("chr_look_reset", [INT(5152), INT(0)])
    CallFunction("chr_look_reset", [INT(40301), INT(0)])
    CallFunction("chr_look_reset", [INT(40302), INT(0)])
    CallFunction("chr_look_reset", [INT(40303), INT(0)])
    CallFunction("chr_look_reset", [INT(40304), INT(0)])
    CallFunction("chr_look_reset", [INT(40305), INT(0)])
    CallFunction("chr_look_reset", [INT(40306), INT(0)])
    CallFunction("chr_look_reset", [INT(40307), INT(0)])
    CallFunction("chr_look_reset", [INT(40308), INT(0)])
    CallFunction("chr_look_reset", [INT(40309), INT(0)])
    CallFunction("chr_look_reset", [INT(40310), INT(0)])
    Command("SetAnimation", [INT(5152), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(40308), INT(3), 'AniAttachE09kmo17'])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEv42005'])
    Command("SetAnimation", [INT(40310), INT(3), 'AniAttachE09kmo17'])
    Command("SetAnimation", [INT(40310), INT(2), 'AniEv42005', INT(-1), FLOAT(1.049999713897705)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40310), FLOAT(0.5), INT(0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvRyoteSiriLoop'])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvPhoneLookLoop', INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvTekosiRyoteLoop', INT(0)])
    CallFunction("chr_set_pos", [INT(5152), FLOAT(-205.3399658203125), FLOAT(27.65899658203125), FLOAT(-303.345947265625), FLOAT(281.345947265625)])
    CallFunction("chr_set_pos", [INT(5301), FLOAT(-206.449951171875), FLOAT(27.660995483398438), FLOAT(-301.302978515625), FLOAT(277.2529296875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-209.66900634765625), FLOAT(27.722999572753906), FLOAT(-304.8369140625), FLOAT(280.8619384765625)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-208.21099853515625), FLOAT(27.625999450683594), FLOAT(-306.9149169921875), FLOAT(281.865966796875)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-209.4599609375), FLOAT(27.729995727539062), FLOAT(-302.701904296875), FLOAT(297.242919921875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-209.41796875), FLOAT(27.746994018554688), FLOAT(-301.9619140625), FLOAT(238.37298583984375)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-208.44195556640625), FLOAT(27.620994567871094), FLOAT(-307.669921875), FLOAT(281.8739013671875)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-208.7449951171875), FLOAT(27.641998291015625), FLOAT(-298.3289794921875), FLOAT(108.68798828125)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-209.71099853515625), FLOAT(27.717994689941406), FLOAT(-305.429931640625), FLOAT(280.8609619140625)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-206.30999755859375), FLOAT(27.695999145507812), FLOAT(-299.02197265625), FLOAT(292.3099365234375)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-208.906005859375), FLOAT(27.63800048828125), FLOAT(-297.85400390625), FLOAT(108.57498168945312)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-208.98095703125), FLOAT(27.625999450683594), FLOAT(-295.513916015625), FLOAT(304.8389892578125)])
    CallFunction("chr_look_chr", [INT(40306), INT(40308), INT(0)])
    CallFunction("chr_look_chr", [INT(40309), INT(40308), INT(0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvRyoteSiriLoop'])
    CallFunction("chr_look_dir", [INT(40301), INT(40), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40302), INT(30), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(40305), INT(40302), INT(0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvRyoteMaeLoop'])
    CallFunction("chr_look_chr", [INT(40303), INT(40304), INT(0)])
    CallFunction("chr_look_chr", [INT(40304), INT(40303), INT(0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvKaiwa'])
    CallFunction("chr_face", [INT(40304), '#E_0#M[#70s5+2ABA5+2AABA5+2ABAAA5+2ABAAAA#0x]#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_4#M_A#B_0'])
    Command("SetAnimation", [INT(5152), INT(2), 'AniEvUdegumiLoop'])
    CallFunction("chr_look_chr", [INT(5301), INT(40306), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5152), INT(40302), FLOAT(0.3999999761581421)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-209.2509765625), FLOAT(30.94300079345703), FLOAT(-304.0589599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-195.7469482421875), FLOAT(28.68499755859375), FLOAT(-308.7349853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-208.40899658203125), FLOAT(28.71099853515625), FLOAT(-302.10498046875), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_face", [INT(40304), '#E_0#M_A#B_0'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvWait', FLOAT(0.5)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40304), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-209.51800537109375), FLOAT(29.04999542236328), FLOAT(-302.2889404296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.743000030517578), FLOAT(-66.96099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9019999504089355), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(40303), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40304), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(40303), FLOAT(65.31698608398438), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_turn_to", [INT(40304), FLOAT(90.10598754882812), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_display_name", [INT(40303), 'Turista'])
    Command("Cmd_text_06", [INT(40303), '<#L_0#G[2]#M_A#B_0>', INT(11), INT(37305), 'Ei, o lançamento vai acontecer nessa direção?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5301), INT(40304), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_display_name", [INT(40304), 'Turista'])
    Command("Cmd_text_06", [INT(40304), '<#E_2#M_A#B_0>', INT(11), INT(37306), 'Sim, da Base Espacial Zeku, né? É bem perto de', INT(10), 'Longlai, não é?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-206.48895263671875), FLOAT(28.738998413085938), FLOAT(-301.2579345703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.296998977661133), FLOAT(71.8389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.917999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(40301), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_dir", [INT(40302), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40301), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40302), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40305), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40306), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40307), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40308), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40309), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40310), INT(5301), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEv42010', INT(0)])
    Command("SetAnimation", [INT(40310), INT(2), 'AniEv42010', INT(0), FLOAT(0.9499998092651367)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-208.98095703125), FLOAT(27.625999450683594), FLOAT(-295.513916015625), FLOAT(205.73895263671875)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-208.864990234375), FLOAT(27.620994567871094), FLOAT(-307.575927734375), FLOAT(12.5469970703125)])
    CallFunction("chr_turn_to", [INT(40301), FLOAT(37.05499267578125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40307), FLOAT(37.05400085449219), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40302), FLOAT(12.539997100830078), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("chr_look_chr", [INT(5301), INT(40304), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvRyoteAtama', INT(-1), INT(1), INT(256)])
    Command("SetAnimation", [INT(5152), INT(2), 'AniEvUdegumiEnd'])
    Command("Cmd_text_06", [INT(5301), '<#E[G]#M_0#B_0>', INT(11), INT(37307), 'Bom, eu não diria que é perto exatamente. Fica bem fundo', INT(10), 'na cordilheira.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5301), '<#E_8#M_0#B_0>', INT(11), INT(37308), 'Especialmente já que estamos no sopé da montanha agora. Daqui,', INT(10), 'a rota mais curta seria o passo da montanha', INT(10), 'sudeste...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-208.38995361328125), FLOAT(28.769996643066406), FLOAT(-298.072998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.2170000076293945), FLOAT(-36.08099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.299999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("chr_set_display_name", [INT(40310), 'Turista'])
    Command("Cmd_text_06", [INT(40310), '<#L_0#G[2]#M_A#B_0>', INT(11), INT(37309), 'Então você pode levar a gente lá amanhã?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5301), INT(40310), FLOAT(0.5)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvRyoteAtamaEnd'])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvGyuRyote'])
    CallFunction("chr_set_display_name", [INT(40306), 'Turista'])
    Command("Cmd_text_06", [INT(40306), '<#E[5]#M_4#B_0>', INT(11), INT(37310), 'Eu também! Quero ver o foguete de perto!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5152), INT(40310), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(5152), FLOAT(321.1639404296875), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(5301), INT(40306), FLOAT(0.5)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvAtamakaki', INT(-1), INT(1), INT(256)])
    Command("Cmd_text_06", [INT(5301), '<#E_8#M_A#B_0>', INT(11), INT(37311), 'Ah, isso pode ser difícil...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-205.48297119140625), FLOAT(29.144996643066406), FLOAT(-303.4149169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.136999130249023), FLOAT(-161.6009521484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.489999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(5152), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(5152), '<#E_0#M_0#B_0>', INT(11), INT(37312), 'Desculpe, pessoal, mas sem chance. O caminho da montanha foi', INT(10), 'fechado pelas autoridades.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(40301), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40302), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40303), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40304), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40305), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40306), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40307), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40308), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40309), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40310), INT(5152), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(40301), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_0#M_2#B_0'])
    Command("Cmd_text_06", [INT(5152), '<#E_8#M_0#B_0>', INT(11), INT(37313), 'E visto que também tem uns monstros perambulando', INT(10), 'por aí, receio que vocês terão que desistir da ideia.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvGyuRyoteEnd'])
    Command("Cmd_text_06", [INT(40303), '<#E_8#M_2#B_0>', INT(11), INT(37314), 'Aff. Que droga!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40310), '<#E_8#M_2#B_0>', INT(11), INT(37315), 'Se é um bloqueio do governo, então provavelmente é para', INT(10), 'nossa própria segurança. Mas ainda assim...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-206.458984375), FLOAT(28.83899688720703), FLOAT(-301.3399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.942996978759766), FLOAT(112.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4140000343322754), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.66299819946289), FLOAT(116.72000122070312), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-209.54400634765625), FLOAT(27.717994689941406), FLOAT(-305.5570068359375), FLOAT(37.05400085449219)])
    CallFunction("chr_look_reset", [INT(5301), FLOAT(0.5)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(5301), '<#E[3]#M_0#B_0>', INT(11), INT(37316), 'Não se preocupem, pessoal!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(40301), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(40301), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40302), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40303), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40304), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40305), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40306), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40307), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40308), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40309), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40310), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5152), INT(5301), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5301), INT(40303), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(5301), '<#E_2#M_0#B_0>', INT(11), INT(37317), 'Vocês conseguirão ver o lançamento do foguete bem claramente', INT(10), 'das ruas de Longlai!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5301), INT(40309), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5301), '<#E[332]#M_4#B_0>', INT(11), INT(37318), 'Eu mesma já vi ambos os lançamentos anteriores—', INT(10), 'com meus próprios olhos!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-207.906005859375), FLOAT(28.81800079345703), FLOAT(-303.7989501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0169992446899414), FLOAT(-157.47998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.215999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.5), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-206.30999755859375), FLOAT(27.71599578857422), FLOAT(-299.02197265625), FLOAT(185.406005859375)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-208.01397705078125), FLOAT(27.792999267578125), FLOAT(-296.8428955078125), FLOAT(167.802978515625)])
    CallFunction("chr_face", [INT(40301), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40302), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40303), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40304), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40305), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40306), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40307), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40308), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40309), '#L_0#G[2]#M_A#B_0'])
    CallFunction("chr_face", [INT(40310), '#L_0#G[2]#M_A#B_0'])
    Command("Cmd_text_06", [INT(40302), '<#E_E#M_A#B_0>', INT(11), INT(37319), 'Sério?!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvGyu'])
    Command("Cmd_text_06", [INT(40301), '<#E_2#M_0#B_0>', INT(11), INT(37320), 'Conta pra gente, onde a gente consegue as melhores vistas?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5301), INT(40301), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvTekosiRyoteEnd'])
    Command("Cmd_text_06", [INT(5301), '<#E[5]#M_4#B_0>', INT(11), INT(37321), 'Hehehe. Quando a gente voltar, vocês podem me contratar pra levar', INT(10), 'vocês a todos os lugares secretos!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-205.13397216796875), FLOAT(28.940994262695312), FLOAT(-303.2119140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.502998352050781), FLOAT(138.8399658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2739992141723633), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-205.21600341796875), FLOAT(28.940994262695312), FLOAT(-303.282958984375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(5301), INT(40304), FLOAT(0.5)])
    CallFunction("chr_face", [INT(5301), '#L_0#G[2]#M[#60sB454B4454B454B45444#0x]#B_0'])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvKaiwa', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(5301), INT(3), INT(0)])
    CallFunction("chr_face", [INT(5152), '#E[9]#M[H]#B_0'])
    Command("SetAnimation", [INT(5152), INT(2), 'AniEvHookaki'])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    Command("Cmd_text_06", [INT(5152), '<#E_8#M_A#B_0>', INT(11), INT(37322), 'Você é mesmo um negociante esperto.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(5152), '#E[#70s110]#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(5152), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5152), INT(10), INT(80), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-205.06597900390625), FLOAT(29.16199493408203), FLOAT(-303.0159912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.725997924804688), FLOAT(77.65399169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8220000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9699997901916504), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(5152), '<#E_0#M_0#B_0>', INT(11), INT(37323), 'Tenho que dizer, fico feliz que esta cidade tenha uma boa vista do', INT(10), 'lançamento. Vai facilitar pra nós bracers mantermos', INT(10), 'todos seguros.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(2.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_reset", [INT(5301), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5152), FLOAT(0.5)])
    Command("SetAnimation", [INT(40308), INT(3), 'AniDetachE09kmo17'])
    Command("SetAnimation", [INT(40310), INT(3), 'AniDetachE09kmo17'])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(40310), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_set_pos", [INT(5152), FLOAT(-169.94696044921875), FLOAT(28.4219970703125), FLOAT(-294.697998046875), FLOAT(268.7579345703125)])
    CallFunction("chr_set_pos", [INT(5301), FLOAT(-169.9649658203125), FLOAT(28.454994201660156), FLOAT(-293.9449462890625), FLOAT(266.6119384765625)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-172.56097412109375), FLOAT(28.383995056152344), FLOAT(-295.4349365234375), FLOAT(63.36399841308594)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-171.71197509765625), FLOAT(28.33899688720703), FLOAT(-296.39697265625), FLOAT(30.117996215820312)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-173.7659912109375), FLOAT(28.409996032714844), FLOAT(-295.0469970703125), FLOAT(80.34698486328125)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-173.406005859375), FLOAT(28.440994262695312), FLOAT(-294.3759765625), FLOAT(90.10598754882812)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-171.5260009765625), FLOAT(28.304000854492188), FLOAT(-297.199951171875), FLOAT(30.125999450683594)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-172.03594970703125), FLOAT(28.47899627685547), FLOAT(-293.4239501953125), FLOAT(121.9949951171875)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-172.81597900390625), FLOAT(28.354995727539062), FLOAT(-296.126953125), FLOAT(63.36299133300781)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-172.50799560546875), FLOAT(28.46399688720703), FLOAT(-293.781005859375), FLOAT(96.2509765625)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-172.3079833984375), FLOAT(28.50799560546875), FLOAT(-292.907958984375), FLOAT(113.71499633789062)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-172.02197265625), FLOAT(28.56999969482422), FLOAT(-291.69189453125), FLOAT(142.27197265625)])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40310), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40302), INT(20), INT(-70), INT(0)])
    CallFunction("chr_look_dir", [INT(40310), INT(20), INT(90), INT(0)])
    CallFunction("chr_look_dir", [INT(5301), INT(15), INT(0), INT(0)])
    CallFunction("chr_face", [INT(40301), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_8#M_A#B_0'])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-171.53997802734375), FLOAT(29.367996215820312), FLOAT(-295.044921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-167.10894775390625), FLOAT(29.383995056152344), FLOAT(-299.700927734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-171.135986328125), FLOAT(29.332000732421875), FLOAT(-294.7069091796875), INT(5), INT(3), INT(-1)])
    Command("SetAnimation", [INT(5301), INT(2), 'AniEvTeburi'])
    CallFunction("chr_face", [INT(5301), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s00+50]#B_0'])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(-4.0), INT(8)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_reset", [INT(5301), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(5301), FLOAT(89.08697509765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(5152), FLOAT(86.406982421875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_reset", [INT(40310), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(5301), FLOAT(0.5)])
    CallFunction("chr_face", [INT(40310), '#E[#70s10]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(5301), FLOAT(0.5)])
    CallFunction("chr_face", [INT(40302), '#E[#70s10]#M_0#B_0'])
    CallFunction("chr_stop_turn", [INT(5301)])
    CallFunction("chr_move_to", [INT(5301), FLOAT(-166.26898193359375), FLOAT(28.474998474121094), FLOAT(-293.885009765625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_stop_turn", [INT(5152)])
    CallFunction("chr_move_to", [INT(5152), FLOAT(-166.14794921875), FLOAT(28.44300079345703), FLOAT(-294.6090087890625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-103.19598388671875), FLOAT(28.91899871826172), FLOAT(-289.260986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.050994873046875), FLOAT(81.75299072265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(24.555999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(25.03899383544922), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(98), INT(2), 'AniEv82205', INT(0)])
    Command("SetAnimation", [INT(99), INT(2), 'AniEv82205', INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(1), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(2), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(3), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(4), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(5), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(6), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(1), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(2), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(3), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(4), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(5), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(6), FLOAT(0.09999999403953552), FLOAT(0.0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(98), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(501), INT(99), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("chr_look_reset", [INT(40301), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40303), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40304), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40305), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40306), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40307), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40308), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40309), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40310), FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(5152), FLOAT(-100.458984375), FLOAT(27.912994384765625), FLOAT(-290.2889404296875), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(5301), FLOAT(-100.95797729492188), FLOAT(27.910995483398438), FLOAT(-289.7509765625), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-102.718994140625), FLOAT(28.03399658203125), FLOAT(-292.0369873046875), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-101.37399291992188), FLOAT(27.98199462890625), FLOAT(-291.6689453125), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-103.906982421875), FLOAT(28.08300018310547), FLOAT(-292.927001953125), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-103.9749755859375), FLOAT(28.070999145507812), FLOAT(-292.1689453125), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-100.6829833984375), FLOAT(27.961997985839844), FLOAT(-291.6729736328125), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-101.89700317382812), FLOAT(27.95800018310547), FLOAT(-290.367919921875), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-102.55099487304688), FLOAT(28.050994873046875), FLOAT(-292.7550048828125), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-102.198974609375), FLOAT(27.986000061035156), FLOAT(-291.0029296875), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-102.510986328125), FLOAT(27.969993591308594), FLOAT(-290.1639404296875), FLOAT(53.06700134277344)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-103.36697387695312), FLOAT(28.024993896484375), FLOAT(-291.1259765625), FLOAT(53.06700134277344)])
    CallFunction("chr_move_to", [INT(5152), FLOAT(-77.89797973632812), FLOAT(29.66199493408203), FLOAT(-275.242919921875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5301), FLOAT(-78.39700317382812), FLOAT(29.62999725341797), FLOAT(-274.7049560546875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-80.15798950195312), FLOAT(29.282997131347656), FLOAT(-276.990966796875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-78.81298828125), FLOAT(29.493995666503906), FLOAT(-276.6229248046875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-81.34597778320312), FLOAT(29.083999633789062), FLOAT(-277.8809814453125), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-81.41400146484375), FLOAT(29.115997314453125), FLOAT(-277.1229248046875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40305), FLOAT(-78.12197875976562), FLOAT(29.597999572753906), FLOAT(-276.626953125), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40306), FLOAT(-79.33599853515625), FLOAT(29.47899627685547), FLOAT(-275.3218994140625), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40307), FLOAT(-79.989990234375), FLOAT(29.29199981689453), FLOAT(-277.708984375), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40308), FLOAT(-79.63699340820312), FLOAT(29.402000427246094), FLOAT(-275.9569091796875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40309), FLOAT(-79.948974609375), FLOAT(29.419998168945312), FLOAT(-275.117919921875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40310), FLOAT(-80.80499267578125), FLOAT(29.255996704101562), FLOAT(-276.0799560546875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_73"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5152), LoadResult(0)])

    Label("Loc_73")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_74"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5301), LoadResult(0)])

    Label("Loc_74")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_75"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40301), LoadResult(0)])

    Label("Loc_75")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_76"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40302), LoadResult(0)])

    Label("Loc_76")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_77"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40303), LoadResult(0)])

    Label("Loc_77")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_78"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40304), LoadResult(0)])

    Label("Loc_78")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_79"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40305), LoadResult(0)])

    Label("Loc_79")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_80"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40306), LoadResult(0)])

    Label("Loc_80")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_81"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40307), LoadResult(0)])

    Label("Loc_81")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_82"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40308), LoadResult(0)])

    Label("Loc_82")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_83"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40309), LoadResult(0)])

    Label("Loc_83")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_84"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40310), LoadResult(0)])

    Label("Loc_84")

    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40651), FLOAT(-12.0), INT(1), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-234.5689697265625), FLOAT(60.99699401855469), FLOAT(-243.136962890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-227.31695556640625), FLOAT(63.31298828125), FLOAT(-230.77099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-237.448974609375), FLOAT(63.37599182128906), FLOAT(-240.9229736328125), INT(5), INT(3), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(40651), FLOAT(-8.0), FLOAT(0.19999998807907104)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_stop_move", [INT(5152), INT(0)])
    CallFunction("chr_stop_move", [INT(5301), INT(0)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_stop_move", [INT(40302), INT(0)])
    CallFunction("chr_stop_move", [INT(40303), INT(0)])
    CallFunction("chr_stop_move", [INT(40304), INT(0)])
    CallFunction("chr_stop_move", [INT(40305), INT(0)])
    CallFunction("chr_stop_move", [INT(40306), INT(0)])
    CallFunction("chr_stop_move", [INT(40307), INT(0)])
    CallFunction("chr_stop_move", [INT(40308), INT(0)])
    CallFunction("chr_stop_move", [INT(40309), INT(0)])
    CallFunction("chr_stop_move", [INT(40310), INT(0)])
    CallFunction("CHR_ERASE", [INT(5152)])
    CallFunction("CHR_ERASE", [INT(5301)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("CHR_ERASE", [INT(40303)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(40305)])
    CallFunction("CHR_ERASE", [INT(40306)])
    CallFunction("CHR_ERASE", [INT(40307)])
    CallFunction("CHR_ERASE", [INT(40308)])
    CallFunction("CHR_ERASE", [INT(40309)])
    CallFunction("CHR_ERASE", [INT(40310)])
    CallFunction("chr_reset_flag", [INT(98), INT(2)])
    CallFunction("chr_reset_flag", [INT(99), INT(2)])
    CallFunction("chr_set_stealth", [INT(98), INT(0), FLOAT(3.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(99), INT(0), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(1), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(2), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(3), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(4), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(5), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(98), INT(6), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(1), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(2), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(3), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(4), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(5), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(99), INT(6), INT(1), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(3.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(3.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(98), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("chr_set_joint_pos", [INT(99), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(1.799999713897705), INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(98), INT(2), 'AniEv82210'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(99), INT(2), 'AniEv82210'])
    CallFunction("sound_play_se", [INT(41580), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41581), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_stop_se", [INT(40651), INT(1)])
    CallFunction("sound_play_se", [INT(41580), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41581), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41243), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-236.376953125), FLOAT(63.98199462890625), FLOAT(-240.26800537109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.229999542236328), FLOAT(-68.39398193359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.698999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(502), INT(40551), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(4), INT(3), INT(8), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_set_display_name", [INT(20), 'Voz'])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0>', INT(11), INT(37324), '<C1>Certo. Todo mundo inteiro?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(20), ''])
    CallFunction("chr_set_display_name", [INT(22), 'Voz'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', INT(11), INT(37325), '<C1>Difícil acreditar que aquele pequeno desvio nos custou o', INT(10), 'dia todo!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(22), ''])
    CallFunction("chr_reset_flag", [INT(108), INT(2)])
    CallFunction("chr_reset_flag", [INT(138), INT(2)])
    CallFunction("chr_reset_flag", [INT(151), INT(2)])
    CallFunction("chr_reset_flag", [INT(152), INT(2)])
    CallFunction("chr_reset_flag", [INT(183), INT(2)])
    CallFunction("chr_reset_flag", [INT(40551), INT(2)])
    CallFunction("chr_play_animeclip", [INT(40551), 'test', INT(0), INT(1), INT(0)])
    CallFunction("chr_set_stealth", [INT(108), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(138), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(151), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(152), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(183), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40551), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40551), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(151), '#E_0#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(108), INT(99), INT(0)])
    CallFunction("chr_look_chr", [INT(138), INT(99), INT(0)])
    CallFunction("chr_look_chr", [INT(151), INT(98), INT(0)])
    CallFunction("chr_look_chr", [INT(152), INT(98), INT(0)])
    CallFunction("chr_look_chr", [INT(183), INT(98), INT(0)])
    CallFunction("sound_play_se", [INT(41451), FLOAT(-9.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_joint_rot", [INT(98), 'Head', INT(-40), INT(0), INT(-8), INT(0), FLOAT(1.299999713897705), INT(3)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_joint_rot", [INT(99), 'Head', INT(-40), INT(0), INT(9), INT(0), FLOAT(1.299999713897705), INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-220.031005859375), FLOAT(98.14199829101562), FLOAT(-336.9599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-238.7239990234375), FLOAT(62.20799255371094), FLOAT(-233.5570068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-215.83099365234375), FLOAT(108.16799926757812), FLOAT(-336.114990234375), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(80.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(40653), FLOAT(-6.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-215.39398193359375), FLOAT(115.7969970703125), FLOAT(-337.0179443359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.863998413085938), FLOAT(-177.54296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.352999687194824), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvByeBye'])
    Command("Cmd_text_06", [INT(183), '<#E[5]#M_0#B_0>', INT(11), INT(37326), 'A gente se vê por aí, pessoal!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvByeByeEnd'])
    Command("Cmd_text_06", [INT(151), '<#E_2#M_A#B_0>', INT(11), INT(37327), 'É com vocês agora. Façam um favor e vão', INT(10), 'até o fim com isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(152), '<#E[1#130w0]#M_0#B_0>', INT(11), INT(37328), 'Se surgir a necessidade, vocês ainda podem nos contatar pelo', INT(10), 'Garten. Que a Deusa proteja vocês.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-214.00897216796875), FLOAT(115.96697998046875), FLOAT(-336.4329833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.183998107910156), FLOAT(144.7769775390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.594999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(98), INT(16)])
    CallFunction("chr_set_flag", [INT(99), INT(16)])
    Command("SetAnimation", [INT(108), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(108), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(37329), 'E que Arusha guie vocês. Fique segura, Fie. Todos vocês.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(138), '<#E_2#M_0#B_0>', INT(11), INT(37330), 'Até mais, Crow! Rean! Nós, cavalheiros, teremos que almoçar', INT(10), 'e falar sobre filmes alguma hora!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(40653), FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-238.38800048828125), FLOAT(64.343994140625), FLOAT(-240.6629638671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.015998840332031), FLOAT(57.5369873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.155998229980469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E_0#M_A#B_0'])
    CallFunction("CHR_CUTIN_RD", [INT(10), INT(20), FLOAT(1.179999828338623), FLOAT(-0.0), INT(190), INT(2)])
    CallFunction("CHR_CUTIN_RU", [INT(11), INT(22), FLOAT(1.2100000381469727), FLOAT(-0.0), INT(190), INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_A#B_0>', INT(11), INT(37331), 'Beleza. Trato feito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_0#B_0>', INT(11), INT(37332), 'Fico no aguardo. Vocês dois fiquem seguros até lá,', INT(10), 'ouviram?'])
    CallFunction("wait_prompt", [])
    CallFunction("ui_close_cutin", [INT(10), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(20), FLOAT(1.0), FLOAT(0.0), '', INT(0)])
    CallFunction("ui_close_cutin", [INT(11), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(22), FLOAT(1.0), FLOAT(0.0), '', INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(40653), FLOAT(-6.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-214.6409912109375), FLOAT(115.59597778320312), FLOAT(-336.596923828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-217.71295166015625), FLOAT(114.2869873046875), FLOAT(-333.3909912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-214.84796142578125), FLOAT(115.656982421875), FLOAT(-336.73291015625), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(63), '<#E_2#M_2#B_0>', INT(11), INT(37333), '<KR><C1>Certo. Pelo que parece, vocês estão indo para um lugar bem', INT(10), 'difícil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_A#B_0>', INT(11), INT(37334), '<K><C1>Por favor, tenham cuidado, pessoal. Faremos o que pudermos para', INT(10), 'apoiar todos no Garten também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_2#M_0#B_0>', INT(11), INT(37335), '<KR><C1>Ah, Mint! Por favor, dê uma atualização nossa para o', INT(10), 'pessoal lá na Thors.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(183), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(183), '<#E[33333332]#M_0#B_0>', INT(11), INT(37336), 'Sim, pode deixar!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(40653), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_ERASE", [INT(151)])
    CallFunction("CHR_ERASE", [INT(152)])
    CallFunction("CHR_ERASE", [INT(183)])
    CallFunction("CHR_ERASE", [INT(138)])
    CallFunction("CHR_ERASE", [INT(108)])
    CallFunction("chr_look_reset", [INT(151), INT(0)])
    CallFunction("chr_look_reset", [INT(152), INT(0)])
    CallFunction("chr_look_reset", [INT(183), INT(0)])
    CallFunction("chr_look_reset", [INT(138), INT(0)])
    CallFunction("chr_look_reset", [INT(108), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-235.91497802734375), FLOAT(133.07196044921875), FLOAT(-505.822998046875), FLOAT(183.8179931640625)])
    CallFunction("screen_dof_set_focus_chr", [INT(40551), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("chr_set_joint_rot", [INT(98), 'Head', INT(-20), INT(0), INT(-3), INT(0), FLOAT(1.299999713897705), INT(3)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_joint_rot", [INT(99), 'Head', INT(-20), INT(0), INT(14), INT(0), FLOAT(1.299999713897705), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-237.27496337890625), FLOAT(65.47000122070312), FLOAT(-244.03497314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.350997924804688), FLOAT(-179.3609619140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.305999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.064998626708984), INT(5), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(8.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40654), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(-14.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-14.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(40551), FLOAT(1.0), FLOAT(2.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40551), FLOAT(0.0), FLOAT(2.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-237.65899658203125), FLOAT(64.08999633789062), FLOAT(-240.26397705078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.289997100830078), FLOAT(38.5989990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.168998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_set_joint_rot", [INT(98), 'Head', INT(0), INT(0), INT(-30), INT(0), FLOAT(1.299999713897705), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_CUTIN_RU", [INT(10), INT(20), FLOAT(1.179999828338623), FLOAT(-0.0), INT(190), INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0>', INT(11), INT(37337), 'Parece que amanhã vai ser um grande dia para', INT(10), 'eles também.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_set_joint_rot", [INT(99), 'Head', INT(0), INT(0), INT(35), INT(0), FLOAT(1.299999713897705), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("CHR_CUTIN_LU", [INT(11), INT(22), FLOAT(1.2100000381469727), FLOAT(-0.0), INT(170), INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(22), '<#E[3]#M_2#B_0>', INT(11), INT(37338), 'Os Dominions, a turma de Elsaim... Quase parece', INT(10), 'que todos naquele grupo têm seus próprios planos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_2#B_0>', INT(11), INT(37339), 'Poxa, a Heiyue também. Embora eu ache que todos estão tentando', INT(10), 'passar a perna no Gabinete Presidencial. Pelo menos isso eles', INT(10), 'têm em comum.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E[3]#M_2#B_0>', INT(11), INT(37340), 'É. O mesmo poderia ser dito dos grupos do Arkride e', INT(10), 'do Kevin.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(21), '<#E_A#M_2#B[3]#H[1]>', INT(11), INT(37341), '<KR>Hum... Vocês dois?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(63), '<#E[9]#M_2#B_0#H[1]>', INT(11), INT(37342), '<KR>Ficaríamos mais do que felizes em participar da conversa', INT(10), 'séria de vocês...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B[7]#H[1]>', INT(11), INT(37343), '<K>Mas nessas circunstâncias, é muito difícil pra gente se', INT(10), 'concentrar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(20), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#L_0#G[2]#M_2#B_0'])
    CallFunction("EMO_PA", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("ui_close_cutin", [INT(10), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(20), FLOAT(1.0), FLOAT(0.0), '', INT(0)])
    CallFunction("ui_close_cutin", [INT(11), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(22), FLOAT(1.0), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_reset_flag", [INT(20), INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(21), INT(16)])
    CallFunction("chr_set_flag", [INT(63), INT(16)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55240', INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEv55241', INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.07999998331069946), FLOAT(0.8039999008178711), FLOAT(0.31999993324279785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.1889999508857727), FLOAT(0.8869998455047607), FLOAT(1.234999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.056999996304512024), FLOAT(1.1059999465942383), FLOAT(0.28999996185302734), INT(3), INT(3), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E[#60s98]#M_A#B[#60s07]'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.017999999225139618), FLOAT(1.1770000457763672), FLOAT(-0.02499999850988388), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.049999237060547), FLOAT(-145.595947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1039996147155762), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.05499999225139618), FLOAT(1.1770000457763672), FLOAT(0.02499999850988388), INT(25), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(22), '#E_8#M_0#B_0'])
    Command("Cmd_text_06", [INT(20), '<#E[G]#M_A#B_0>', INT(11), INT(37344), 'Desculpe. Eu não teria conseguido carregar vocês nas', INT(10), 'mãos do Soldat com segurança.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(63), '<#E[1]#M_0#B_0>', INT(11), INT(37345), 'Tudo bem. Foi uma emergência.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#L[17]#G[4]#M_2#B_0#H[0]>', INT(11), INT(37346), 'Embora agora que eu penso nisso, eu poderia apenas ter', INT(10), 'voado na Claiomh Solais...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.046999990940093994), FLOAT(1.0479998588562012), FLOAT(0.056999996304512024), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.087997436523438), FLOAT(156.531005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.114999771118164), INT(15), INT(2), INT(-1)])
    CallFunction("chr_set_flag", [INT(20), INT(2)])
    CallFunction("chr_set_flag", [INT(63), INT(2)])
    CallFunction("chr_set_flag", [INT(21), INT(2)])
    CallFunction("chr_reset_flag", [INT(22), INT(2)])
    CallFunction("chr_reset_flag", [INT(169), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(22), '<#E[P]#M_0#B_0>', INT(11), INT(37347), 'Acho melhor a gente correr e tirar vocês garotas daqui,', INT(10), 'né?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(169), INT(22), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(169), '<#L[3]#G[4]#M_2#B_0>', INT(11), INT(37348), 'Ei! Qual é, Crow! Pelo menos finja estar um pouco', INT(10), 'envergonhado!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("map_change_env", [INT(3)])
    CallFunction("chr_reset_flag", [INT(20), or1(INT(2), INT(16))])
    CallFunction("chr_reset_flag", [INT(22), or1(INT(2), INT(16))])
    CallFunction("chr_reset_flag", [INT(21), or1(INT(2), INT(16))])
    CallFunction("chr_reset_flag", [INT(63), or1(INT(2), INT(16))])
    CallFunction("chr_reset_flag", [INT(169), or1(INT(2), INT(16))])
    CallFunction("chr_look_reset", [INT(169), INT(0)])
    Command("SetAnimation", [INT(98), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(99), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEv82245', INT(0)])
    Command("SetAnimation", [INT(187), INT(2), 'AniEv82245', INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-235.3759765625), FLOAT(27.759994506835938), FLOAT(-252.84698486328125), FLOAT(35.32398986816406)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-235.126953125), FLOAT(27.79999542236328), FLOAT(-251.7259521484375), FLOAT(150.69500732421875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-231.7760009765625), FLOAT(27.82799530029297), FLOAT(-253.30096435546875), FLOAT(80.89999389648438)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-232.01800537109375), FLOAT(27.784996032714844), FLOAT(-254.35498046875), FLOAT(138.74896240234375)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-234.2039794921875), FLOAT(27.78399658203125), FLOAT(-252.48199462890625), FLOAT(339.18896484375)])
    CallFunction("chr_set_pos", [INT(187), FLOAT(-235.699951171875), FLOAT(27.82599639892578), FLOAT(-250.95098876953125), FLOAT(145.469970703125)])
    CallFunction("chr_attach_chr", [INT(187), 'Ride_Point', INT(21), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(98), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(99), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_reset_flag", [INT(187), INT(2)])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E[9]#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_0#B_0#H[0]'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0#H[0]'])
    CallFunction("chr_look_chr", [INT(20), INT(98), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(98), INT(0)])
    CallFunction("chr_set_look_ik_influence", [INT(20), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_look_ik_influence", [INT(169), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-238.34698486328125), FLOAT(32.813995361328125), FLOAT(-255.656982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-225.95098876953125), FLOAT(28.79999542236328), FLOAT(-265.739013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-234.447998046875), FLOAT(28.758995056152344), FLOAT(-252.093994140625), INT(6), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiLoop', INT(0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-4.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("SOUND_PLAY_BGM", [INT(304), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("ui_chapter_name_visual", [INT(0), 'vis3_4034', FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEv82246'])
    Command("SetAnimation", [INT(187), INT(2), 'AniEv82246'])
    CallFunction("chr_wait_animeclip", [INT(21), INT(0)])
    CallFunction("chr_detach_chr", [INT(187), INT(21)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(63), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(21), INT(98), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(21), FLOAT(0.2999999523162842), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(21), FLOAT(47.9169921875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-235.32000732421875), FLOAT(29.089996337890625), FLOAT(-252.781005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.327999114990234), FLOAT(-133.3089599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8379993438720703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(20), INT(169), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(20), FLOAT(0.5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[#70s98]#M_A#B_0>', INT(11), INT(37349), 'Teremos sorte se não formos descobertos até de manhã.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(21), '#E[#70s10]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(21), INT(20), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(21), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(21), FLOAT(161.626953125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_face", [INT(169), '#E[1]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(169), INT(20), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(169), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(169), '<#E_0#M_0#B_0>', INT(11), INT(37350), 'A-Acho que ficaremos bem. Tenho certeza que o CID', INT(10), 'e o Exército Republicano estão com as mãos cheias.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_A#B_0>', INT(11), INT(37351), 'Se tivéssemos voado direto para a base espacial,', INT(10), 'provavelmente teríamos sido descobertos e', INT(10), 'capturados imediatamente...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-231.906982421875), FLOAT(29.28099822998047), FLOAT(-253.760986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.991996765136719), FLOAT(164.33099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5289998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(63), '#E_0#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(63), INT(20), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(63), FLOAT(297.06494140625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(22), FLOAT(297.10400390625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(63), '<#E_0#M_A#B_0>', INT(11), INT(37352), 'Pois é. Embora não pareça haver nenhuma', INT(10), 'vigilância.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(20), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(21), '#E_0#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(63), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(63), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(63), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(20), FLOAT(105.14999389648438), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(169), FLOAT(120.04998779296875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(22)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_0#B_0>', INT(11), INT(37353), 'Estou meio tenso desde ontem. Por que a gente não', INT(10), 'corre pra Longlai mais cedo pra podermos dar', INT(10), 'uma relaxada?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', INT(11), INT(37354), 'Provavelmente vai estar bem lotado. Você fez os', INT(10), 'arranjos com eles, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-235.3699951171875), FLOAT(29.09099578857422), FLOAT(-252.82196044921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.431999206542969), FLOAT(-86.948974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.68699836730957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(21), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(22), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E[#70s10]#M_A#B_0>', INT(11), INT(37355), 'Sim, mas foi tão de última hora, me senti mal', INT(10), 'por jogar isso neles do nada.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_0#B_0>', INT(11), INT(37356), 'Se bem me lembro, você e sua família vieram aqui numa', INT(10), 'viagem no início do ano passado, certo?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_turn_to", [INT(169), FLOAT(206.43798828125), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(169), '<#E_0#M_0#B_0>', INT(11), INT(37357), 'Ah, Rean. A pousada Asas de Fênix da sua família não', INT(10), 'tem uma conexão com um lugar aqui em Calvard?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-235.3389892578125), FLOAT(29.294998168945312), FLOAT(-252.89898681640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.247997283935547), FLOAT(-124.10897827148438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2089996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3439998626708984), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E[#70s10]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(169), FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-4.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("CHR_HEAD_YES", [INT(20), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E[11111110]#M_A#B_0>', INT(11), INT(37358), 'Isso mesmo. É a pousada de águas termais mais famosa de', INT(10), 'Longlai—Hekizanro.'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_face", [INT(20), '#E[#70s110]#M_A#B_0'])
    CallFunction("chr_look_reset", [INT(20), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(20), INT(5), INT(12), FLOAT(0.7999999523162842)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(2.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20ed5
    set_current_function("EV_03A_00_00_END")
    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03A_00_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20ef9
    set_current_function("QSR301_04_00")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(7604), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-72.11798095703125), UNDEF(0x0), FLOAT(33.29798889160156), UNDEF(0x0), FLOAT(-230.4329833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.9739990234375), UNDEF(0x0), FLOAT(-97.93499755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.107999801635742), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(32262), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(-66.52398681640625), UNDEF(0x0), FLOAT(31.92499542236328), UNDEF(0x0), FLOAT(-231.5379638671875), UNDEF(0x0), FLOAT(286.9019775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-66.10800170898438), UNDEF(0x0), FLOAT(31.968994140625), UNDEF(0x0), FLOAT(-229.8800048828125), UNDEF(0x0), FLOAT(264.8819580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-71.77999877929688), UNDEF(0x0), FLOAT(31.90399932861328), UNDEF(0x0), FLOAT(-230.5799560546875), UNDEF(0x0), FLOAT(275.7139892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-68.2919921875), UNDEF(0x0), FLOAT(31.875999450683594), UNDEF(0x0), FLOAT(-230.26300048828125), UNDEF(0x0), FLOAT(269.4599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-67.5419921875), UNDEF(0x0), FLOAT(31.91399383544922), UNDEF(0x0), FLOAT(-229.5999755859375), UNDEF(0x0), FLOAT(257.8900146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-67.0159912109375), UNDEF(0x0), FLOAT(31.929000854492188), UNDEF(0x0), FLOAT(-230.63897705078125), UNDEF(0x0), FLOAT(274.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-68.29397583007812), UNDEF(0x0), FLOAT(31.87799835205078), UNDEF(0x0), FLOAT(-231.0849609375), UNDEF(0x0), FLOAT(279.2698974609375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(45100), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>'A place of repose seated before the great water", UNDEF(0x0), INT(10), UNDEF(0x0), "dragon clan'... That's probably this rest area right in", UNDEF(0x0), INT(10), UNDEF(0x0), 'front of the falls.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-106.61398315429688), UNDEF(0x0), FLOAT(43.74198913574219), UNDEF(0x0), FLOAT(-292.699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-83.37997436523438), UNDEF(0x0), FLOAT(36.845001220703125), UNDEF(0x0), FLOAT(-281.219970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-106.61398315429688), UNDEF(0x0), FLOAT(41.00199890136719), UNDEF(0x0), FLOAT(-292.699951171875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#L_0#G[2]#M_4#B_0>', UNDEF(0x0), '<K>Heh. Hell of a sight to drink in here.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), '<K>Only thing that could make it better is an ACTUAL', UNDEF(0x0), INT(10), UNDEF(0x0), 'drink to go with it.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), "<KR>It's one of Calvard's top 100 sights for a reason.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), '<KR>The Eastern vegetation and rocky mountains create', UNDEF(0x0), INT(10), UNDEF(0x0), 'an enchanting, almost mystical landscape.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_4#M_A#B_0>', UNDEF(0x0), "<KR>Agreed. It's enough to entrance you for hours on end.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>But more important right now is the fishing rod.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<K>Yeah. We've finally found it.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(10009), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), '<C1>Obtained </C>', UNDEF(0x0), INT(17), UNDEF(0x0), INT(350), UNDEF(0x0), '<C1>!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-66.56997680664062), UNDEF(0x0), FLOAT(31.920997619628906), UNDEF(0x0), FLOAT(-234.5999755859375), UNDEF(0x0), FLOAT(126.90899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-66.95700073242188), UNDEF(0x0), FLOAT(31.91899871826172), UNDEF(0x0), FLOAT(-236.3599853515625), UNDEF(0x0), FLOAT(63.964996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-67.8499755859375), UNDEF(0x0), FLOAT(31.89899444580078), UNDEF(0x0), FLOAT(-235.65997314453125), UNDEF(0x0), FLOAT(88.9019775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-67.35299682617188), UNDEF(0x0), FLOAT(31.909996032714844), UNDEF(0x0), FLOAT(-235.89697265625), UNDEF(0x0), FLOAT(83.0269775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-67.18499755859375), UNDEF(0x0), FLOAT(31.912994384765625), UNDEF(0x0), FLOAT(-235.25), UNDEF(0x0), FLOAT(95.86599731445312), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(-67.98797607421875), UNDEF(0x0), FLOAT(31.897994995117188), UNDEF(0x0), FLOAT(-236.65399169921875), UNDEF(0x0), FLOAT(62.05400085449219), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-66.75399780273438), UNDEF(0x0), FLOAT(31.923995971679688), UNDEF(0x0), FLOAT(-237.2039794921875), UNDEF(0x0), FLOAT(42.10899353027344), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMgFish', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0330', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0330', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(-65.31900024414062), UNDEF(0x0), FLOAT(33.490997314453125), UNDEF(0x0), FLOAT(-235.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-66.14398193359375), UNDEF(0x0), FLOAT(33.25599670410156), UNDEF(0x0), FLOAT(-235.57098388671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.535999298095703), UNDEF(0x0), FLOAT(-97.64498901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0959997177124023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>So this is the Taigongwang, eh? Pretty snazzy.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<K>Yeah. It seems like it was made of Onyx Steel, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), '<K>Now that I hold it, it does feel similar to a well-honed', UNDEF(0x0), INT(10), UNDEF(0x0), 'blade—imposing, powerful, and above all, reliable.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>Wouldn't take much to convince me that it can fish", UNDEF(0x0), INT(10), UNDEF(0x0), 'up a legendary Guardian.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "<K>I feel like you're kind of a match for each other, Rean.", UNDEF(0x0), INT(10), UNDEF(0x0), 'It fits in your hand just like a sword.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Yeah... Really becomes you, same as your tachi.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(7), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>The thing's a beaut, I'll give it that. Just don't go", UNDEF(0x0), INT(10), UNDEF(0x0), "making an ass of yourself swingin' it around.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "<K>Haha... Well, I won't know if I can handle it until", UNDEF(0x0), INT(10), UNDEF(0x0), 'I try.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "<K>Wait. There's a piece of paper tied on here...", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41001), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-66.18899536132812), UNDEF(0x0), FLOAT(33.18798828125), UNDEF(0x0), FLOAT(-234.719970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.208999633789062), UNDEF(0x0), FLOAT(24.4949951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.727999687194824), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0330', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachMemo', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-66.56997680664062), UNDEF(0x0), FLOAT(31.920997619628906), UNDEF(0x0), FLOAT(-234.5999755859375), UNDEF(0x0), FLOAT(126.90899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-66.156982421875), UNDEF(0x0), FLOAT(31.930999755859375), UNDEF(0x0), FLOAT(-235.333984375), UNDEF(0x0), FLOAT(353.3070068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-65.96697998046875), UNDEF(0x0), FLOAT(31.932998657226562), UNDEF(0x0), FLOAT(-234.23699951171875), UNDEF(0x0), FLOAT(194.16595458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-65.6619873046875), UNDEF(0x0), FLOAT(31.94499969482422), UNDEF(0x0), FLOAT(-234.93096923828125), UNDEF(0x0), FLOAT(299.0479736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-66.87100219726562), UNDEF(0x0), FLOAT(31.91899871826172), UNDEF(0x0), FLOAT(-235.2249755859375), UNDEF(0x0), FLOAT(52.49299621582031), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(-67.33999633789062), UNDEF(0x0), FLOAT(31.906997680664062), UNDEF(0x0), FLOAT(-235.46600341796875), UNDEF(0x0), FLOAT(46.36799621582031), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-65.9169921875), UNDEF(0x0), FLOAT(31.93499755859375), UNDEF(0x0), FLOAT(-236.00396728515625), UNDEF(0x0), FLOAT(335.949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(-66.20700073242188), UNDEF(0x0), FLOAT(33.26300048828125), UNDEF(0x0), FLOAT(-234.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(13), UNDEF(0x0), '<C1>By passing thusly through the hands of one master', UNDEF(0x0), INT(10), UNDEF(0x0), 'after another shall the Taigongwang reunite with the', UNDEF(0x0), INT(10), UNDEF(0x0), "Eight Wizards by fate's design.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(13), UNDEF(0x0), '<C1>However, there may yet be others who are worthy.', UNDEF(0x0), INT(10), UNDEF(0x0), 'The question now is: will you prove among them?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<K>This almost sounds as if...', UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>...as if whoever wrote this knew Rean would come.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3]#M[0]#B_0>', UNDEF(0x0), '<KR>...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>...Let's just report back to Kukai for now.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR301_04_00

    CallFunction("EVENT_BEGIN", [INT(7604)])
    CallFunction("camera_lookat", [FLOAT(-72.11798095703125), FLOAT(33.29798889160156), FLOAT(-230.4329833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.9739990234375), FLOAT(-97.93499755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.107999801635742), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("flag", [INT(32262)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    JumpWhenFalse("Loc_45", LoadVar("VAR_0"))
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(7), '', '', INT(0)])

    Label("Loc_45")

    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(7), INT(0), INT(0)])

    Label("Loc_46")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_47", LoadResult(0))
    CallFunction("chr_set_pos", [INT(7), FLOAT(-66.52398681640625), FLOAT(31.92499542236328), FLOAT(-231.5379638671875), FLOAT(286.9019775390625)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-66.10800170898438), FLOAT(31.968994140625), FLOAT(-229.8800048828125), FLOAT(264.8819580078125)])

    Label("Loc_47")

    CallFunction("chr_set_pos", [INT(20), FLOAT(-71.77999877929688), FLOAT(31.90399932861328), FLOAT(-230.5799560546875), FLOAT(275.7139892578125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-68.2919921875), FLOAT(31.875999450683594), FLOAT(-230.26300048828125), FLOAT(269.4599609375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-67.5419921875), FLOAT(31.91399383544922), FLOAT(-229.5999755859375), FLOAT(257.8900146484375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-67.0159912109375), FLOAT(31.929000854492188), FLOAT(-230.63897705078125), FLOAT(274.6119384765625)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-68.29397583007812), FLOAT(31.87799835205078), FLOAT(-231.0849609375), FLOAT(279.2698974609375)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvTekosiLoop', INT(-1), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(20), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(45100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0>', "<KR>'Um local de repouso situado diante do clã do grande dragão", INT(10), "de água'... Provavelmente é essa área de descanso bem em", INT(10), 'frente às cachoeiras.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-106.61398315429688), FLOAT(43.74198913574219), FLOAT(-292.699951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-83.37997436523438), FLOAT(36.845001220703125), FLOAT(-281.219970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-106.61398315429688), FLOAT(41.00199890136719), FLOAT(-292.699951171875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(22), '<#L_0#G[2]#M_4#B_0>', '<K>Heh. Que vista incrível pra apreciar aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E[1]#M_4#B_0>', '<K>A única coisa que deixaria melhor seria uma bebida DE VERDADE', INT(10), 'pra acompanhar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E[5]#M_4#B_0>', '<KR>É uma das 100 melhores vistas de Calvard por um motivo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E[1]#M_4#B_0>', '<KR>A vegetação oriental e as montanhas rochosas criam', INT(10), 'uma paisagem encantadora, quase mística.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_4#M_A#B_0>', '<KR>Concordo. É o suficiente para te fascinar por horas a fio.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_0#B_0>', '<KR>Mas o mais importante agora é a vara de pescar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', '<K>Sim. Finalmente a encontramos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(10009), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), INT(16), '<C1>Obteve </C>', INT(17), INT(350), '<C1>!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-66.56997680664062), FLOAT(31.920997619628906), FLOAT(-234.5999755859375), FLOAT(126.90899658203125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-66.95700073242188), FLOAT(31.91899871826172), FLOAT(-236.3599853515625), FLOAT(63.964996337890625)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-67.8499755859375), FLOAT(31.89899444580078), FLOAT(-235.65997314453125), FLOAT(88.9019775390625)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-67.35299682617188), FLOAT(31.909996032714844), FLOAT(-235.89697265625), FLOAT(83.0269775390625)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-67.18499755859375), FLOAT(31.912994384765625), FLOAT(-235.25), FLOAT(95.86599731445312)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_48", LoadResult(0))
    CallFunction("chr_set_pos", [INT(7), FLOAT(-67.98797607421875), FLOAT(31.897994995117188), FLOAT(-236.65399169921875), FLOAT(62.05400085449219)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-66.75399780273438), FLOAT(31.923995971679688), FLOAT(-237.2039794921875), FLOAT(42.10899353027344)])

    Label("Loc_48")

    Command("SetAnimation", [INT(20), INT(2), 'AniMgFish', FLOAT(0.0)])
    Command("SetAnimation", [INT(20), INT(3), 'AniDetachEqu0330', FLOAT(0.0)])
    Command("SetAnimation", [INT(20), INT(3), 'AniAttachEqu0330', FLOAT(0.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiFLoop', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_49", LoadResult(0))
    CallFunction("chr_look_pos", [INT(8), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])
    CallFunction("chr_look_pos", [INT(7), FLOAT(-65.31900024414062), FLOAT(33.490997314453125), FLOAT(-235.531982421875), INT(0)])

    Label("Loc_49")

    CallFunction("chr_face", [INT(20), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(21), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(63), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(169), '#E_0#M_0#B_0'])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-66.14398193359375), FLOAT(33.25599670410156), FLOAT(-235.57098388671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.535999298095703), FLOAT(-97.64498901367188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0959997177124023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ONE_CAMERA_EV", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', '<K>Então esta é a Taigongwang, hã? Bem elegante.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', '<K>É. Parece que foi feita de Aço de Ônix também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_A#B_0>', '<K>Agora que estou segurando, parece mesmo com uma lâmina bem', INT(10), 'afiada—imponente, poderosa e, acima de tudo, confiável.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(63), '<#E_0#M_A#B_0>', '<KR>Não precisaria de muito para me convencer de que ela pode pescar', INT(10), 'um Guardião lendário.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(169), INT(20), FLOAT(0.5)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvRyoteSiri', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(169), '<#E[5]#M_0#B_0>', '<K>Sinto que vocês combinam um com o outro, Rean.', INT(10), 'Ela cabe na sua mão exatamente como uma espada.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(21), '#E_0#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(20), FLOAT(0.5)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_50", LoadResult(0))
    CallFunction("chr_look_chr", [INT(8), INT(20), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(7), INT(20), FLOAT(0.5)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8), '<#E_0#M_0#B_0>', '<KR>Sim... Realmente combina com você, igual à sua tachi.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(7), '<#E_2#M_0#B_0>', '<KR>A coisa é uma beleza, tenho que admitir. Só não vá fazer', INT(10), 'papel de bobo balançando isso por aí.'])
    CallFunction("wait_prompt", [])

    Label("Loc_50")

    Command("Cmd_text_06", [INT(20), '<#E[1]#M_A#B_0>', '<K>Haha... Bom, não vou saber se consigo manejá-la até', INT(10), 'que eu tente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#L_0#G[2]#M_0#B_0>', '<K>Espere. Tem um pedaço de papel amarrado aqui...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-30.0), INT(1)])
    CallFunction("fade_out", [FLOAT(0.7999999523162842), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41001), FLOAT(5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("terminate", [INT(65535), INT(241)])
    CallFunction("camera_lookat", [FLOAT(-66.18899536132812), FLOAT(33.18798828125), FLOAT(-234.719970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.208999633789062), FLOAT(24.4949951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.727999687194824), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_0#M_2#B_0'])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_51", LoadResult(0))
    CallFunction("chr_face", [INT(8), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(7), '#E_0#M_2#B_0'])

    Label("Loc_51")

    Command("SetAnimation", [INT(63), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(20), INT(3), 'AniDetachEqu0330', FLOAT(0.0)])
    Command("SetAnimation", [INT(20), INT(3), 'AniAttachMemo', FLOAT(0.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvToridasiKamiLoop', FLOAT(0.0), INT(1), INT(64)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-66.56997680664062), FLOAT(31.920997619628906), FLOAT(-234.5999755859375), FLOAT(126.90899658203125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-66.156982421875), FLOAT(31.930999755859375), FLOAT(-235.333984375), FLOAT(353.3070068359375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-65.96697998046875), FLOAT(31.932998657226562), FLOAT(-234.23699951171875), FLOAT(194.16595458984375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-65.6619873046875), FLOAT(31.94499969482422), FLOAT(-234.93096923828125), FLOAT(299.0479736328125)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-66.87100219726562), FLOAT(31.91899871826172), FLOAT(-235.2249755859375), FLOAT(52.49299621582031)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_52", LoadResult(0))
    CallFunction("chr_set_pos", [INT(7), FLOAT(-67.33999633789062), FLOAT(31.906997680664062), FLOAT(-235.46600341796875), FLOAT(46.36799621582031)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-65.9169921875), FLOAT(31.93499755859375), FLOAT(-236.00396728515625), FLOAT(335.949951171875)])
    CallFunction("chr_update", [INT(7)])
    CallFunction("chr_update", [INT(8)])

    Label("Loc_52")

    CallFunction("chr_update", [INT(20)])
    CallFunction("chr_update", [INT(22)])
    CallFunction("chr_update", [INT(21)])
    CallFunction("chr_update", [INT(63)])
    CallFunction("chr_update", [INT(169)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    CallFunction("chr_look_pos", [INT(8), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])
    CallFunction("chr_look_pos", [INT(7), FLOAT(-66.20700073242188), FLOAT(33.26300048828125), FLOAT(-234.74798583984375), INT(0)])

    Label("Loc_53")

    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ONE_CAMERA_EV", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(0.7999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(13), '<C1>Ao passar assim pelas mãos de um mestre', INT(10), 'após o outro, a Taigongwang deve se reunir com os', INT(10), 'Oito Magos pelo desígnio do destino.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(13), '<C1>No entanto, pode haver outros que sejam dignos.', INT(10), 'A questão agora é: você provará estar entre eles?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_face", [INT(20), '#E[1]#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_54", LoadResult(0))
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(7), '#E_2#M_2#B_0'])

    Label("Loc_54")

    CallFunction("EMO_TEN", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_TEN", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("party_is_join", [INT(8), INT(-1)])
    JumpWhenFalse("Loc_55", LoadResult(0))
    CallFunction("EMO_TEN", [INT(8), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(7), INT(0), INT(0), INT(0), FLOAT(1.0)])

    Label("Loc_55")

    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_look_chr", [INT(21), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(21), '<K>Isso quase soa como se...', '<#E_2#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(169), INT(20), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuan', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B_0>', '<KR>...como se quem escreveu isso soubesse que o Rean viria.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E[3]#M[0]#B_0>', '<KR>...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0>', '<KR>...Vamos apenas reportar ao Kukai por enquanto.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x22c83
    set_current_function("QSR301_04_00_END")
    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(350), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-59.14799499511719), UNDEF(0x0), FLOAT(32.31700134277344), UNDEF(0x0), FLOAT(-234.073974609375), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.888999938964844), UNDEF(0x0), FLOAT(-105.98797607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR301_04_00_END

    CallFunction("item_add", [INT(350), INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-59.14799499511719), FLOAT(32.31700134277344), FLOAT(-234.073974609375), FLOAT(90.0)])
    CallFunction("camera_rotate", [FLOAT(9.888999938964844), FLOAT(-105.98797607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22d1c
    set_current_function("QSR302_04_00_TOWA_DASH")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions QSR302_04_00_TOWA_DASH

    CallFunction("chr_wait_move", [INT(169)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvBtlWait', FLOAT(0.2999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22d58
    set_current_function("QSR302_04_00")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(7614), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.28399658203125), UNDEF(0x0), FLOAT(12.06399917602539), UNDEF(0x0), FLOAT(31.821998596191406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.661998748779297), UNDEF(0x0), FLOAT(149.6319580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.169999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evgun001', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '', UNDEF(0x0), 'mon0029', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '', UNDEF(0x0), 'mon0029', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '', UNDEF(0x0), 'mon0101_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), '', UNDEF(0x0), 'mon0101_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), '', UNDEF(0x0), 'mon0101_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8072), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), '#E[8,]#M[2,]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-15.89699935913086), UNDEF(0x0), FLOAT(10.226997375488281), UNDEF(0x0), FLOAT(44.72698974609375), UNDEF(0x0), FLOAT(238.6419677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-13.491996765136719), UNDEF(0x0), FLOAT(10.174999237060547), UNDEF(0x0), FLOAT(44.92298889160156), UNDEF(0x0), FLOAT(238.6419677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-14.505996704101562), UNDEF(0x0), FLOAT(10.062999725341797), UNDEF(0x0), FLOAT(47.80799865722656), UNDEF(0x0), FLOAT(238.6419677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-16.04399871826172), UNDEF(0x0), FLOAT(10.161998748779297), UNDEF(0x0), FLOAT(46.222991943359375), UNDEF(0x0), FLOAT(238.6419677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-12.61199951171875), UNDEF(0x0), FLOAT(10.086997985839844), UNDEF(0x0), FLOAT(47.26499938964844), UNDEF(0x0), FLOAT(238.6419677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(-33.28399658203125), UNDEF(0x0), FLOAT(11.168998718261719), UNDEF(0x0), FLOAT(31.58899688720703), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-30.675994873046875), UNDEF(0x0), FLOAT(11.083000183105469), UNDEF(0x0), FLOAT(35.537994384765625), UNDEF(0x0), FLOAT(220.07696533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-37.813995361328125), UNDEF(0x0), FLOAT(11.086997985839844), UNDEF(0x0), FLOAT(33.95500183105469), UNDEF(0x0), FLOAT(132.55499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-32.998992919921875), UNDEF(0x0), FLOAT(10.916999816894531), UNDEF(0x0), FLOAT(37.12699890136719), UNDEF(0x0), FLOAT(183.85595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-36.082000732421875), UNDEF(0x0), FLOAT(11.017997741699219), UNDEF(0x0), FLOAT(36.332000732421875), UNDEF(0x0), FLOAT(147.5889892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-28.820999145507812), UNDEF(0x0), FLOAT(11.091999053955078), UNDEF(0x0), FLOAT(33.774993896484375), UNDEF(0x0), FLOAT(235.47198486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(45100), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '*pant* *pant*', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-33.13398742675781), UNDEF(0x0), FLOAT(11.027999877929688), UNDEF(0x0), FLOAT(35.11799621582031), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(41361), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-32.78199768066406), UNDEF(0x0), FLOAT(12.391998291015625), UNDEF(0x0), FLOAT(34.62300109863281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.781999588012695), UNDEF(0x0), FLOAT(17.271995544433594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.632999420166016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.447999954223633), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Is this...really it for me...?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42045), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42044), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(42045), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(42044), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(63), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(56.16899108886719), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(53.14399719238281), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(63.94999694824219), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(62.45298767089844), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(59.985992431640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-22.12799835205078), UNDEF(0x0), FLOAT(10.493999481201172), UNDEF(0x0), FLOAT(40.77398681640625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-20.548995971679688), UNDEF(0x0), FLOAT(10.477996826171875), UNDEF(0x0), FLOAT(40.43998718261719), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-22.196998596191406), UNDEF(0x0), FLOAT(10.39699935913086), UNDEF(0x0), FLOAT(42.964996337890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-22.909996032714844), UNDEF(0x0), FLOAT(10.470996856689453), UNDEF(0x0), FLOAT(41.88299560546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-21.024993896484375), UNDEF(0x0), FLOAT(10.433998107910156), UNDEF(0x0), FLOAT(41.98199462890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(169), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSR302_04_00_TOWA_DASH', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.724998474121094), UNDEF(0x0), FLOAT(11.711997985839844), UNDEF(0x0), FLOAT(40.196990966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.177999496459961), UNDEF(0x0), FLOAT(-116.60800170898438), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.309999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.0), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), '<K>Looks like we made it in the nick of time!', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), "<KR>Let's sweep them out!", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR302_04_00

    CallFunction("EVENT_BEGIN", [INT(7614)])
    CallFunction("camera_lookat", [FLOAT(-33.28399658203125), FLOAT(12.06399917602539), FLOAT(31.821998596191406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.661998748779297), FLOAT(149.6319580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.169999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evgun001', INT(1)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(8072), '', '', INT(0)])
    CallFunction("chr_create", [INT(62990), '', 'mon0029', INT(0)])
    CallFunction("chr_create", [INT(62991), '', 'mon0029', INT(0)])
    CallFunction("chr_create", [INT(62992), '', 'mon0101_c11', INT(0)])
    CallFunction("chr_create", [INT(62993), '', 'mon0101_c11', INT(0)])
    CallFunction("chr_create", [INT(62994), '', 'mon0101_c11', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8072), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("CHR_SETARM", [INT(20), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(63), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(21), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(169), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(22), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8072), INT(2), 'AniEvMaekagamiLoop', INT(0)])
    CallFunction("chr_face", [INT(8072), '#E[8,]#M[2,]#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-15.89699935913086), FLOAT(10.226997375488281), FLOAT(44.72698974609375), FLOAT(238.6419677734375)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-13.491996765136719), FLOAT(10.174999237060547), FLOAT(44.92298889160156), FLOAT(238.6419677734375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-14.505996704101562), FLOAT(10.062999725341797), FLOAT(47.80799865722656), FLOAT(238.6419677734375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-16.04399871826172), FLOAT(10.161998748779297), FLOAT(46.222991943359375), FLOAT(238.6419677734375)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-12.61199951171875), FLOAT(10.086997985839844), FLOAT(47.26499938964844), FLOAT(238.6419677734375)])
    CallFunction("chr_set_pos", [INT(8072), FLOAT(-33.28399658203125), FLOAT(11.168998718261719), FLOAT(31.58899688720703), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-30.675994873046875), FLOAT(11.083000183105469), FLOAT(35.537994384765625), FLOAT(220.07696533203125)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-37.813995361328125), FLOAT(11.086997985839844), FLOAT(33.95500183105469), FLOAT(132.55499267578125)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-32.998992919921875), FLOAT(10.916999816894531), FLOAT(37.12699890136719), FLOAT(183.85595703125)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-36.082000732421875), FLOAT(11.017997741699219), FLOAT(36.332000732421875), FLOAT(147.5889892578125)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-28.820999145507812), FLOAT(11.091999053955078), FLOAT(33.774993896484375), FLOAT(235.47198486328125)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(21), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(63), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(22), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(169), INT(8072), FLOAT(0.0)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(45100)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(8072), '<#E[9]#M_2#B_0>', '*ofega* *ofega*'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(62992), FLOAT(-33.13398742675781), FLOAT(11.027999877929688), FLOAT(35.11799621582031), FLOAT(0.7999999523162842), INT(1), INT(0)])
    CallFunction("chr_face", [INT(8072), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(8072), INT(62992), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41361), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-32.78199768066406), FLOAT(12.391998291015625), FLOAT(34.62300109863281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.781999588012695), FLOAT(17.271995544433594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.632999420166016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.447999954223633), INT(5), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(8072), '<#E_8#M_2#B_0><K>', 'É...realmente o fim para mim...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_wait_move", [INT(62992)])
    CallFunction("sound_play_se", [INT(42045), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42044), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(62992), FLOAT(-0.5), FLOAT(0.0), FLOAT(-0.5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvBtlDamage'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_stop_se", [INT(42045), FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42044), FLOAT(0.5)])
    CallFunction("chr_face", [INT(8072), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(8072), INT(63), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(8072), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(62990), FLOAT(56.16899108886719), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_turn_to", [INT(62994), FLOAT(53.14399719238281), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(62993), FLOAT(63.94999694824219), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_turn_to", [INT(62991), FLOAT(62.45298767089844), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(62992), FLOAT(59.985992431640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvBtlDash'])
    CallFunction("chr_move_to", [INT(20), FLOAT(-22.12799835205078), FLOAT(10.493999481201172), FLOAT(40.77398681640625), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(21), FLOAT(-20.548995971679688), FLOAT(10.477996826171875), FLOAT(40.43998718261719), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(22), FLOAT(-22.196998596191406), FLOAT(10.39699935913086), FLOAT(42.964996337890625), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(63), FLOAT(-22.909996032714844), FLOAT(10.470996856689453), FLOAT(41.88299560546875), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(169), FLOAT(-21.024993896484375), FLOAT(10.433998107910156), FLOAT(41.98199462890625), multiply(FLOAT(4.0), FLOAT(1.5)), INT(0), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_85"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(20), LoadResult(0)])

    Label("Loc_85")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_86"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(21), LoadResult(0)])

    Label("Loc_86")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_87"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(22), LoadResult(0)])

    Label("Loc_87")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_88"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(63), LoadResult(0)])

    Label("Loc_88")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_89"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(169), LoadResult(0)])

    Label("Loc_89")

    Command("Cmd_system_03", [INT(169), INT(0), 'QSR302_04_00_TOWA_DASH'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-23.724998474121094), FLOAT(11.711997985839844), FLOAT(40.196990966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.177999496459961), FLOAT(-116.60800170898438), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.309999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(55.0), FLOAT(15.0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(63), '<#L_0#G[3]#M_2#B_0>', '<K>Parece que chegamos bem na hora!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_6#B_0>', '<KR>Vamos varrê-los daqui!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24006
    set_current_function("QSR302_04_00_END")
    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSR302_04_00', UNDEF(0x0), 'btl_QSR302_04_00', UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

#Instructions QSR302_04_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSR302_04_00', 'btl_QSR302_04_00', INT(128), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24063
    set_current_function("QSR302_04_01")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(7615), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.358993530273438), UNDEF(0x0), FLOAT(11.488998413085938), UNDEF(0x0), FLOAT(41.80999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.482994079589844), UNDEF(0x0), FLOAT(11.910999298095703), UNDEF(0x0), FLOAT(39.39799499511719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-23.321998596191406), UNDEF(0x0), FLOAT(10.494998931884766), UNDEF(0x0), FLOAT(41.75), UNDEF(0x0), FLOAT(234.39398193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-24.407997131347656), UNDEF(0x0), FLOAT(10.477996826171875), UNDEF(0x0), FLOAT(42.75498962402344), UNDEF(0x0), FLOAT(183.406005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-23.33899688720703), UNDEF(0x0), FLOAT(10.459999084472656), UNDEF(0x0), FLOAT(42.5159912109375), UNDEF(0x0), FLOAT(215.95098876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-24.884994506835938), UNDEF(0x0), FLOAT(10.513999938964844), UNDEF(0x0), FLOAT(42.282989501953125), UNDEF(0x0), FLOAT(164.49896240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-24.031997680664062), UNDEF(0x0), FLOAT(10.491996765136719), UNDEF(0x0), FLOAT(42.34700012207031), UNDEF(0x0), FLOAT(202.052978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(-24.63299560546875), UNDEF(0x0), FLOAT(10.63699722290039), UNDEF(0x0), FLOAT(39.41099548339844), UNDEF(0x0), FLOAT(1.7709999084472656), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(8072), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(-24.587997436523438), UNDEF(0x0), FLOAT(10.573997497558594), UNDEF(0x0), FLOAT(40.84700012207031), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.157997131347656), UNDEF(0x0), FLOAT(11.73699951171875), UNDEF(0x0), FLOAT(41.707000732421875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(63), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(45100), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '<K>Y-You saved me...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>Are you guys bracers?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Just me, actually.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You see, we're here at your mother's request...", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Rean and the group explained that they had accepted', UNDEF(0x0), INT(10), UNDEF(0x0), 'a 4SPG from Miyuki on behalf of Arkride Solutions.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.630996704101562), UNDEF(0x0), FLOAT(11.690998077392578), UNDEF(0x0), FLOAT(40.907989501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.595996856689453), UNDEF(0x0), FLOAT(-115.75900268554688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4489994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(53.766998291015625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'My mom sent substitute spriggans to come get me...?', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E[9]#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<K>Well, more to track you down and make sure you', UNDEF(0x0), INT(10), UNDEF(0x0), 'were safe.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>We won't force you to meet with your mother against", UNDEF(0x0), INT(10), UNDEF(0x0), 'your will.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.165000915527344), UNDEF(0x0), FLOAT(11.669998168945312), UNDEF(0x0), FLOAT(42.39399719238281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.675998687744141), UNDEF(0x0), FLOAT(8.201000213623047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.746999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'But if even the tiniest part of you wants to have a', UNDEF(0x0), INT(10), UNDEF(0x0), 'serious conversation with her...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "...then it'd be our pleasure to arrange that.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.583999633789062), UNDEF(0x0), FLOAT(11.751998901367188), UNDEF(0x0), FLOAT(40.89399719238281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.47599983215332), UNDEF(0x0), FLOAT(-119.15899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1429996490478516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'I...hated my mom for the longest time.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'So I started acting out in every way I could.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8072), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedaki', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), 'Doing one bad thing after another...', UNDEF(0x0), INT(10), UNDEF(0x0), "Saying all this stuff I never should've...", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E[9]#M_2#B[3]>', UNDEF(0x0), 'I thought...it was no wonder she left me for good.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), '<K>Hmm...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.513999938964844), UNDEF(0x0), FLOAT(11.64699935913086), UNDEF(0x0), FLOAT(40.808990478515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.916000366210938), UNDEF(0x0), FLOAT(-137.8389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4389991760253906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8072), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "The thing is... I'm too afraid to own up to that.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'So...just the thought of facing her scares me, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), 'But... Even then, she still worried about me...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<K>I see... Those are your genuine sentiments, then.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.362998962402344), UNDEF(0x0), FLOAT(11.865997314453125), UNDEF(0x0), FLOAT(42.373992919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3239998817443848), UNDEF(0x0), FLOAT(32.00099182128906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7709999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'Well, parents come in all different sorts and', UNDEF(0x0), INT(10), UNDEF(0x0), 'situations.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Sure, there's no forgiving what your mother did...", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But when we talked, her love came through in every', UNDEF(0x0), INT(10), UNDEF(0x0), 'word she said about you, no question.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'I can say that with just as much certainty.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8072), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Her desire to make a fresh start was unmistakably', UNDEF(0x0), INT(10), UNDEF(0x0), 'sincere.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E[9]#M[2]#B_0>', UNDEF(0x0), '<KR>...', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.576995849609375), UNDEF(0x0), FLOAT(11.768997192382812), UNDEF(0x0), FLOAT(40.88398742675781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.515998840332031), UNDEF(0x0), FLOAT(-109.39898681640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0689997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8072), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "...O-Okay. I've made up my mind.", UNDEF(0x0), INT(10), UNDEF(0x0), "I'll... I'll try talking with my mom!", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<K>Heh. Roger that.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>I'll get in touch with Angela about this, too.", UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>With that, Rean and the others brought everyone', UNDEF(0x0), INT(10), UNDEF(0x0), 'together so that Jed and Miyuki could speak face', UNDEF(0x0), INT(10), UNDEF(0x0), 'to face.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR302_04_01

    CallFunction("EVENT_BEGIN", [INT(7615)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-24.358993530273438), FLOAT(11.488998413085938), FLOAT(41.80999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-25.482994079589844), FLOAT(11.910999298095703), FLOAT(39.39799499511719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(8072), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8072), INT(0), INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeaponDisarm', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeaponDisarm', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniAttachWeaponDisarm', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeaponDisarm', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(63), '#E_0#M_A#B_0'])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-23.321998596191406), FLOAT(10.494998931884766), FLOAT(41.75), FLOAT(234.39398193359375)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-24.407997131347656), FLOAT(10.477996826171875), FLOAT(42.75498962402344), FLOAT(183.406005859375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-23.33899688720703), FLOAT(10.459999084472656), FLOAT(42.5159912109375), FLOAT(215.95098876953125)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-24.884994506835938), FLOAT(10.513999938964844), FLOAT(42.282989501953125), FLOAT(164.49896240234375)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-24.031997680664062), FLOAT(10.491996765136719), FLOAT(42.34700012207031), FLOAT(202.052978515625)])
    CallFunction("chr_set_pos", [INT(8072), FLOAT(-24.63299560546875), FLOAT(10.63699722290039), FLOAT(39.41099548339844), FLOAT(1.7709999084472656)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(21), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(63), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(22), INT(8072), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(169), INT(8072), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(8072), FLOAT(-24.587997436523438), FLOAT(10.573997497558594), FLOAT(40.84700012207031), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("camera_lookat", [FLOAT(-24.157997131347656), FLOAT(11.73699951171875), FLOAT(41.707000732421875), INT(3), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8072), INT(63), FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(45100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(8072), '<#E_8#M_A#B_0>', '<K>V-Vocês me salvaram...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(8072)])
    CallFunction("chr_look_chr", [INT(8072), INT(20), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(8072), '<#E_0#M_2#B_0>', '<K>Vocês são bracers?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(63), '<#E_0#M_A#B_0>', 'Só eu, na verdade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_0#B_0>', 'Veja bem, estamos aqui a pedido da sua mãe...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(8072), '#E_E#M_2#B_0'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvTeburi', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(20), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s00+5010]#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(65535), '<C1>Rean e o grupo explicaram que haviam aceitado', INT(10), 'um 4SPG da Miyuki em nome da Arkride Solutions.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-24.630996704101562), FLOAT(11.690998077392578), FLOAT(40.907989501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.595996856689453), FLOAT(-115.75900268554688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4489994049072266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(22), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(8072), FLOAT(53.766998291015625), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(8072), '<#E_E#M_2#B_0>', 'Minha mãe enviou spriggans substitutos pra vir me buscar...?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(8072), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(8072), INT(-15), INT(0), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(8072), '<#E[9]#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E[1]#M_2#B_0>', '<K>Bem, mais pra te rastrear e garantir que você', INT(10), 'estivesse seguro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_2#M_2#B_0>', '<K>Não vamos te forçar a encontrar sua mãe contra', INT(10), 'a sua vontade.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-24.165000915527344), FLOAT(11.669998168945312), FLOAT(42.39399719238281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.675998687744141), FLOAT(8.201000213623047), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.746999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvTemune', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(169), '<#E[3]#M_2#B_0>', 'Mas se tiver nem que seja uma pequena parte de você que queira ter uma', INT(10), 'conversa séria com ela...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_0#M_0#B_0>', '...então seria um prazer para nós arranjar isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EMO_TEN", [INT(8072), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("CHR_LOOK_RESET", [INT(8072), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8072), INT(169), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-24.583999633789062), FLOAT(11.751998901367188), FLOAT(40.89399719238281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.47599983215332), FLOAT(-119.15899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1429996490478516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(8072), '<#E_8#M_2#B_0>', 'Eu... odiei minha mãe por muito tempo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8072), '<#E[9]#M_2#B_0>', 'Então comecei a me comportar mal de todas as formas que podia.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(8072), INT(2), 'AniEvKatatedaki', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8072), '<#E_8#M_2#B[3]>', 'Fazendo uma coisa ruim atrás da outra...', INT(10), 'Falando todas essas coisas que eu nunca deveria ter dito...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8072), '<#E[9]#M_2#B[3]>', 'Eu pensei... que não era surpresa ela ter me deixado de vez.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(22), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvTemuneEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(20), '<#E[3]#M_0#B_0>', '<K>Hmm...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-24.513999938964844), FLOAT(11.64699935913086), FLOAT(40.808990478515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.916000366210938), FLOAT(-137.8389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4389991760253906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8072), INT(20), FLOAT(0.5)])
    Command("SetAnimation", [INT(8072), INT(2), 'AniEvKatatedakiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8072), '<#E_8#M_2#B_0>', 'O problema é... tenho medo demais de admitir isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8072), '<#E[9]#M_2#B_0>', 'Então... só o pensamento de encará-la me assusta também.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(8072), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(8072), '<#E_8#M_2#B[3]>', 'Mas... Mesmo assim, ela ainda se preocupou comigo...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(20), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_0#B_0>', '<K>Entendo... Esses são seus sentimentos genuínos, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-23.362998962402344), FLOAT(11.865997314453125), FLOAT(42.373992919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.3239998817443848), FLOAT(32.00099182128906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7709999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_2#B_0>', 'Bem, pais vêm em todos os tipos e', INT(10), 'situações diferentes.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(8072), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(8072), INT(22), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(22), '<#E[3]#M_2#B_0>', 'Claro, não dá pra perdoar o que sua mãe fez...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B_0>', 'Mas quando conversamos, o amor dela transpareceu em cada', INT(10), 'palavra que ela disse sobre você, sem dúvida.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(20), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_A#B_0>', 'Posso dizer isso com a mesma certeza.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8072), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'O desejo dela de recomeçar era inconfundivelmente', INT(10), 'sincero.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8072), '<#E[9]#M[2]#B_0>', '<KR>...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(-24.576995849609375), FLOAT(11.768997192382812), FLOAT(40.88398742675781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.515998840332031), FLOAT(-109.39898681640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0689997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(8072), '<#E_2#M_2#B_0>', '...T-Tá bom. Eu me decidi.', INT(10), 'Eu vou... Eu vou tentar falar com a minha mãe!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(169), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(63), '<#E_0#M_A#B_0>', '<K>Heh. Entendido.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(169), '<#E_0#M_0#B_0>', '<K>Vou entrar em contato com a Angela sobre isso também.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Com isso, Rean e os outros reuniram todos', INT(10), 'para que Jed e Miyuki pudessem falar cara', INT(10), 'a cara.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x255ae
    set_current_function("QSR302_04_01_END")
    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSR302_04_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x255ff
    set_current_function("QSM010_00_00")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(7820), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-157.68695068359375), UNDEF(0x0), FLOAT(30.295997619628906), UNDEF(0x0), FLOAT(-330.7760009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.549999237060547), UNDEF(0x0), FLOAT(-119.70098876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-152.53497314453125), UNDEF(0x0), FLOAT(27.896995544433594), UNDEF(0x0), FLOAT(-326.9530029296875), UNDEF(0x0), FLOAT(222.00897216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(45100), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A fearsome foe is prowling around.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM010_00_00

    CallFunction("EVENT_BEGIN", [INT(7820)])
    CallFunction("camera_lookat", [FLOAT(-157.68695068359375), FLOAT(30.295997619628906), FLOAT(-330.7760009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.549999237060547), FLOAT(-119.70098876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-152.53497314453125), FLOAT(27.896995544433594), FLOAT(-326.9530029296875), FLOAT(222.00897216796875)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(45100)])
    CallFunction("CHR_SETARM", [INT(20), INT(0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Um inimigo temível está rondando.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSM010_00_00_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x258d2
    set_current_function("QSM010_00_00_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSM010_00_00', UNDEF(0x0), 'btl_QSM010_00_00', UNDEF(0x0), INT(128), UNDEF(0x0), INT(7821), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(34910), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-88.27899169921875), UNDEF(0x0), FLOAT(28.04999542236328), UNDEF(0x0), FLOAT(-282.409912109375), UNDEF(0x0), FLOAT(235.67999267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-124.31997680664062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM010_00_00_END

    CallFunction("QSM010_00_00_SELECT_00", [])
    CallFunction("QuestBattleFind", [INT(63)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_56", equal(LoadResult(0), INT(0)))
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSM010_00_00', 'btl_QSM010_00_00', INT(128), INT(7821)])
    JUMP('Loc_57')

    Label("Loc_56")

    CallFunction("reset_flag", [INT(34910)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-88.27899169921875), FLOAT(28.04999542236328), FLOAT(-282.409912109375), FLOAT(235.67999267578125)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-124.31997680664062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])

    Label("Loc_57")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x259d2
    set_current_function("QSM010_00_00_SELECT_00")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions QSM010_00_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_58", equal(LoadResult(0), INT(-1)))
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Exterminar', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Deixar pra lá', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_59", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_60')

    Label("Loc_59")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_60")

    POP(4)

    Label("Loc_58")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b24
    set_current_function("QSM010_00_01")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(7821), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM010_00_01

    CallFunction("EVENT_BEGIN", [INT(7821)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25bdb
    set_current_function("QSM010_00_01_END")
    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5152), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-88.27899169921875), UNDEF(0x0), FLOAT(28.04999542236328), UNDEF(0x0), FLOAT(-282.409912109375), UNDEF(0x0), FLOAT(235.67999267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-124.31997680664062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM010_00_01_END

    CallFunction("QuestBattleResult", [INT(63)])
    CallFunction("QuestEnd", [INT(63)])
    CallFunction("event_reset_talk_chr_flag", [INT(5152), INT(1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-88.27899169921875), FLOAT(28.04999542236328), FLOAT(-282.409912109375), FLOAT(235.67999267578125)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-124.31997680664062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c98
    set_current_function("MP_SPOT_251")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(3752), UNDEF(0x0)],
    )

#Instructions MP_SPOT_251

    CallFunction("set_flag", [INT(3752)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()