from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m3000",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_02C_0014",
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
	name= "CHR_HEAD_AROUND_L",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "CHR_RESET_BIKE_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_RESET_CAR_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "CHR_SET_CAR_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "EMO_HATENA",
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
	name= "EV_02C_16_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_16_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_16_00_PEOPLE_RUN",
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
	name= "Gaya_A_098",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_A_165",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_A_173",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "IS_PARTY_IN_2P",
	input_args  = [UNDEF(0x1), UNDEF(0x5), UNDEF(0x5)],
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
	name= "LP_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "LP_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "LP_Statue",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MAPOBJ_DISABLE",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "MAPOBJ_ENABLE",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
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
	name= "QSM002_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM002_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM002_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM002_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM002_01_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM002_02_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM002_02_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "ST_Back_Town",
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
	name= "ST_To_m3010",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_To_m5000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TALK_BEGIN",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(4.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TALK_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TK_M3000_PMANAGER",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_M3000_POLICE_M",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_M3000_POLICE_W",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_10",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_11",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_13",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_14",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_16",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_17",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_18",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_19",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_M3000_PMANAGER",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_M3000_POLICE_M",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_M3000_POLICE_W",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "chr_create_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_delete_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_set_joint_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_set_stand_type",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_wait_move",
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
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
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
	name= "global_work",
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
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_lookpoint_set_shop",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "mes_effect_coordinate",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), FLOAT(2.0)],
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
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_voice3D",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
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
	name= "sound_wait_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "talk_entry",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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

#-------------------------
#original file addr: 0x1fb10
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
#original file addr: 0x1fb22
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
#original file addr: 0x1fb38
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
#original file addr: 0x1fb53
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
#original file addr: 0x1fb69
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
#original file addr: 0x1fb93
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
#original file addr: 0x1fbae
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
#original file addr: 0x1fbc9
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
#original file addr: 0x1fbee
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
#original file addr: 0x1fc0e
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
#original file addr: 0x1fc38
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
#original file addr: 0x1fc53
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
#original file addr: 0x1fc87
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
#original file addr: 0x1fc9d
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
#original file addr: 0x1fcb8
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
#original file addr: 0x1fcd8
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
#original file addr: 0x1fd02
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
#original file addr: 0x1fd18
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
#original file addr: 0x1fd3d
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
#original file addr: 0x1fd62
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
#original file addr: 0x1fd8c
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
#original file addr: 0x1fdbb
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
#original file addr: 0x1fdea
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
#original file addr: 0x1fe19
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
#original file addr: 0x1fe3e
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
#original file addr: 0x1fe63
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
#original file addr: 0x1fe7e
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
#original file addr: 0x1fe94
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
#original file addr: 0x1feb9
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
#original file addr: 0x1fede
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
#original file addr: 0x1fef4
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
#original file addr: 0x1ff01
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
#original file addr: 0x1ff21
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
#original file addr: 0x1ff5a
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
#original file addr: 0x1ff75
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
#original file addr: 0x1ff95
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
#original file addr: 0x1ffa7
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
#original file addr: 0x1ffc2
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
#original file addr: 0x1ffd8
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
#original file addr: 0x1ffe5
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
#original file addr: 0x1fffc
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
#original file addr: 0x20012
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
#original file addr: 0x2002d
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
#original file addr: 0x20057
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
#original file addr: 0x20072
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
#original file addr: 0x2008d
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
#original file addr: 0x2009f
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
#original file addr: 0x200b5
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
#original file addr: 0x200cb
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
#original file addr: 0x200e1
    set_current_function("map_lookpoint_set_shop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(51), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_lookpoint_set_shop

    Command("Cmd_map_33", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x200fc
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
#original file addr: 0x20117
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
#original file addr: 0x2013c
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
#original file addr: 0x2015c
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
#original file addr: 0x2017c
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
#original file addr: 0x20192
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
#original file addr: 0x201ad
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
#original file addr: 0x201cd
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
#original file addr: 0x201e8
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
#original file addr: 0x2020d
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
#original file addr: 0x20228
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
#original file addr: 0x2023e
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
#original file addr: 0x20259
    set_current_function("chr_delete_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(130), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_delete_joint_controller

    Command("Cmd_characters_82", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2027e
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
#original file addr: 0x202b7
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
#original file addr: 0x202eb
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2032a
    set_current_function("EMO_HATENA")
    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HATENA

    CallFunction("chr_show_emotion", [INT(25), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20369
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x203a8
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
#original file addr: 0x203d7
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
#original file addr: 0x203f2
    set_current_function("chr_set_stand_type")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(144), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stand_type

    Command("Cmd_characters_90", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20417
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
#original file addr: 0x2042e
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
#original file addr: 0x2044e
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
#original file addr: 0x20473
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
#original file addr: 0x2049d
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
#original file addr: 0x204c7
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
#original file addr: 0x204e7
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
#original file addr: 0x20502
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
#original file addr: 0x20519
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
#original file addr: 0x20534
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
#original file addr: 0x20572
    set_current_function("TALK_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TALK_BEGIN

    CallFunctionFromAnotherScript("system", "OnTalkBegin", [LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2059c
    set_current_function("TALK_END")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEndCam', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEnd', UNDEF(0x0)],
    )

#Instructions TALK_END

    CallFunction("event_get_mode", [])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(3)))
    CallFunctionFromAnotherScript("system", "OnTalkEndCam", [])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunctionFromAnotherScript("system", "OnTalkEnd", [])

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x205e5
    set_current_function("LP_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventBegin', UNDEF(0x0)],
    )

#Instructions LP_BEGIN

    CallFunctionFromAnotherScript("system", "OnGeneralEventBegin", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x205fd
    set_current_function("LP_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventEnd', UNDEF(0x0)],
    )

#Instructions LP_END

    CallFunctionFromAnotherScript("system", "OnGeneralEventEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20615
    set_current_function("ST_PLAY")
    add_struct(
	id = 138,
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
#original file addr: 0x20665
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
#original file addr: 0x20684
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
#original file addr: 0x206ab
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
#original file addr: 0x206c3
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
#original file addr: 0x206e7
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
#original file addr: 0x206ff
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
#original file addr: 0x20717
    set_current_function("talk_entry")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions talk_entry

    Command("Cmd_event_1F", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20737
    set_current_function("event_get_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

#Instructions event_get_mode

    Command("Cmd_event_19", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20740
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
#original file addr: 0x2074d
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
#original file addr: 0x2076d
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
#original file addr: 0x2077a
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
#original file addr: 0x20790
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
#original file addr: 0x207a6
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
#original file addr: 0x207cb
    set_current_function("mes_effect_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_effect_coordinate

    Command("Cmd_text_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x207eb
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
#original file addr: 0x207f8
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
#original file addr: 0x2080e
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
#original file addr: 0x20833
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
#original file addr: 0x20853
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
#original file addr: 0x2087d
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
#original file addr: 0x20893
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
#original file addr: 0x208a5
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
#original file addr: 0x208b7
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
#original file addr: 0x208dc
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
#original file addr: 0x2090b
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
#original file addr: 0x20930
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
#original file addr: 0x20987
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
#original file addr: 0x209a2
    set_current_function("sound_play_voice3D")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice3D

    Command("Cmd_sound_21", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x209ea
    set_current_function("sound_wait_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_wait_voice

    Command("Cmd_sound_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20a05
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
#original file addr: 0x20a45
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
#original file addr: 0x20a79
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
#original file addr: 0x20a8f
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
#original file addr: 0x20ab4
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
#original file addr: 0x20ade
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
#original file addr: 0x20b08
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
#original file addr: 0x20b1e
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
#original file addr: 0x20b3e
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
#original file addr: 0x20b63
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
#original file addr: 0x20b7a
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
#original file addr: 0x20b95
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
#original file addr: 0x20bce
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
#original file addr: 0x20be4
    set_current_function("CROSS_FADE")
    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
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
#original file addr: 0x20c24
    set_current_function("DOF_ON")
    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_3')

    Label("Loc_2")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_3")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20cd2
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
#original file addr: 0x20d08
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
#original file addr: 0x20d3e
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
#original file addr: 0x20d74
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
#original file addr: 0x20daa
    set_current_function("CHR_SHOW")
    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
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
#original file addr: 0x20de9
    set_current_function("CHR_ERASE")
    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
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
#original file addr: 0x20e28
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20e6a
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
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
#original file addr: 0x20f55
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20f85
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20faa
    set_current_function("MAPOBJ_ENABLE")
    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_ENABLE

    CallFunction("map_obj_reset_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20fcf
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 120,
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
#original file addr: 0x21066
    set_current_function("IS_PARTY_IN_2P")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions IS_PARTY_IN_2P

    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(9024))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_2"), INT(1)))
    AssignVar("VAR_4", INT(9011))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_4")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_2"), INT(2)))
    AssignVar("VAR_4", INT(9012))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_2"), INT(3)))
    AssignVar("VAR_4", INT(9013))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_2"), INT(6)))
    AssignVar("VAR_4", INT(9014))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_2"), INT(4)))
    AssignVar("VAR_4", INT(9015))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_2"), INT(10)))
    AssignVar("VAR_4", INT(9016))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("PARAM_2"), INT(5)))
    AssignVar("VAR_4", INT(9017))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_2"), INT(19)))
    AssignVar("VAR_4", INT(9023))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_5')

    Label("Loc_12")

    AssignVar("VAR_4", 'パーティ離脱判定が設定されていないキャラです')
    POP2(1)
    AssignVar("VAR_4", INT(0))
    SAVERESULT(0)
    Return()

    Label("Loc_5")

    CallFunction("flag", [LoadVar("VAR_3")])
    JumpWhenFalse("Loc_13", isfalse(LoadResult(0)))
    JumpWhenFalse("Loc_14", equal(LoadVar2("PARAM_1"), INT(65535)))
    AssignVar("VAR_4", LoadVar("PARAM_2"))
    WriteAtIndex("VAR_4", index="PARAM_1")
    JUMP('Loc_15')

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar2("PARAM_0"), INT(65535)))
    AssignVar("VAR_4", LoadVar("PARAM_2"))
    WriteAtIndex("VAR_4", index="PARAM_0")

    Label("Loc_15")

    AssignVar("VAR_4", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_13")

    AssignVar("VAR_4", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x211ff
    set_current_function("CHR_SET_CAR_RIDE")
    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_CAR_RIDE

    CallFunction("chr_set_wind_influence", [LoadVar("PARAM_6"), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_dynamic_bone_move_sensitivity", [LoadVar("PARAM_6"), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x212bf
    set_current_function("CHR_RESET_CAR_RIDE")
    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'LockBackHair', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(211), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'LockBackHair', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions CHR_RESET_CAR_RIDE

    CallFunction("chr_set_wind_influence", [LoadVar("PARAM_1"), FLOAT(1.0), INT(0), INT(3)])
    CallFunction("chr_set_dynamic_bone_move_sensitivity", [LoadVar("PARAM_1"), FLOAT(-1.0)])
    CallFunction("chr_detach_chr", [LoadVar("PARAM_0"), LoadVar("PARAM_1")])
    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniWait', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_1"), INT(10), INT(1)])
    CallFunction("chr_has_ani_function", [LoadVar("PARAM_1"), 'LockBackHair'])
    JumpWhenFalse("Loc_16", LoadResult(0))
    Command("Cmd_characters_D3", [LoadVar("PARAM_1"), 'LockBackHair', INT(0)])

    Label("Loc_16")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x213a4
    set_current_function("CHR_SET_BIKE_RIDE")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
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
#original file addr: 0x21424
    set_current_function("CHR_RESET_BIKE_RIDE")
    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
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
    JumpWhenFalse("Loc_17", LoadResult(0))
    Command("Cmd_characters_D3", [LoadVar("PARAM_1"), 'LockBackHair', INT(0)])

    Label("Loc_17")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21509
    set_current_function("Init")
    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = ['t_npc_m3000', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_m3000'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21527
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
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
#original file addr: 0x2155d
    set_current_function("LPST_setting")
    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['LP_Zihanki_0', UNDEF(0x0), INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['LP_Zihanki_0', UNDEF(0x0), INT(170), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("map_lookpoint_set_shop", ['LP_Zihanki_0', INT(170)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_18", LoadResult(0))

    Label("Loc_18")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2159d
    set_current_function("OBJECT_setting")
    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['NPC_Camera_ATARI', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_door00', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Cars', UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['EV_door01', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car02', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car03', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car04', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car05', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car06', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_bus', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['GIORDANO_CAR', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car01B', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_guildcar', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_cidcar', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_door00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_door03', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['EV_door02', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32091), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_car01B', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32210), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32215), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Cars', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_door00', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_door02', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_door03', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car30', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car31', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car32', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car33', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car34', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car35', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car36', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car37', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car38', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car39', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['Van_car', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['Bergard_bike', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['Renne_scooter', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32210), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_car04', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_cidcar', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_bus', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['NPC_Camera_ATARI', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_door00', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Cars', UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['EV_door01', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car02', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car03', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car04', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car05', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car06', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_bus', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['GIORDANO_CAR', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_car01B', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_guildcar', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_cidcar', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_door00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_door03', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['EV_door02', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32091), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_car01B', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32210), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32215), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Cars', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['EV_door00', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_door00b', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_door02', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_door03', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car30', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car31', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car32', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car33', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car34', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car35', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car36', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car37', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car38', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['EV_02C_16_00_Car39', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['Van_car', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['Bergard_bike', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['Renne_scooter', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32210), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_car04', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_cidcar', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['EV_bus', UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("MAPOBJ_DISABLE", ['NPC_Camera_ATARI'])
    CallFunction("MAPOBJ_ENABLE", ['EV_door00'])
    CallFunction("MAPOBJ_DISABLE", ['EV_door00b'])
    CallFunction("map_group_set_noload", ['EV_02C_16_00_Cars'])
    CallFunction("map_obj_set_flag", ['EV_door01', INT(393216)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_19", LoadResult(0))
    CallFunction("MAPOBJ_DISABLE", ['EV_car02'])
    CallFunction("MAPOBJ_DISABLE", ['EV_car03'])
    CallFunction("MAPOBJ_DISABLE", ['EV_car04'])
    CallFunction("MAPOBJ_DISABLE", ['EV_car05'])
    CallFunction("MAPOBJ_DISABLE", ['EV_car06'])
    CallFunction("MAPOBJ_DISABLE", ['EV_bus'])
    CallFunction("MAPOBJ_DISABLE", ['GIORDANO_CAR'])
    CallFunction("MAPOBJ_DISABLE", ['EV_car01B'])
    CallFunction("MAPOBJ_DISABLE", ['EV_guildcar'])
    CallFunction("MAPOBJ_DISABLE", ['EV_cidcar'])
    CallFunction("map_obj_play_animeclip", ['EV_door00', 'wait1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_door03', 'wait1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['EV_door02', INT(393216)])
    CallFunction("flag", [INT(32069)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32091)])
    JumpWhenFalse("Loc_20", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("MAPOBJ_ENABLE", ['EV_car01B'])

    Label("Loc_20")

    CallFunction("flag", [INT(32210)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32215)])
    JumpWhenFalse("Loc_21", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("map_group_reset_noload", ['EV_02C_16_00_Cars'])
    CallFunction("MAPOBJ_DISABLE", ['EV_door00'])
    CallFunction("MAPOBJ_ENABLE", ['EV_door00b'])
    CallFunction("map_obj_reset_flag", ['EV_door00b', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_door00b', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_door02', INT(393216)])
    CallFunction("map_obj_play_animeclip", ['EV_door03', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_21", LoadResult(0))
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car30', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car31', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car32', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car33', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car34', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car35', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car36', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car37', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car38', INT(1024)])
    CallFunction("map_obj_reset_flag", ['EV_02C_16_00_Car39', INT(1024)])
    CallFunction("map_obj_reset_flag", ['Van_car', INT(1024)])
    CallFunction("map_obj_reset_flag", ['Bergard_bike', INT(1024)])
    CallFunction("map_obj_reset_flag", ['Renne_scooter', INT(1024)])

    Label("Loc_21")

    CallFunction("flag", [INT(32210)])
    JumpWhenFalse("Loc_19", isfalse(LoadResult(0)))
    CallFunction("MAPOBJ_ENABLE", ['EV_car04'])
    CallFunction("MAPOBJ_ENABLE", ['EV_cidcar'])
    CallFunction("MAPOBJ_ENABLE", ['EV_bus'])

    Label("Loc_19")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a8b
    set_current_function("TK_npc_setting_M3000_PMANAGER")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_M3000_PMANAGER

    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_22", LoadResult(0))
    JUMP('Loc_23')

    Label("Loc_22")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_23", LoadResult(0))

    Label("Loc_23")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ad1
    set_current_function("TK_npc_setting_M3000_POLICE_M")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E[2]#M_2', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_M3000_POLICE_M

    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_24", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E[2]#M_2'])

    Label("Loc_24")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b11
    set_current_function("TK_npc_setting_M3000_POLICE_W")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E[2]#M_2', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_M3000_POLICE_W

    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_25", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E[2]#M_2'])

    Label("Loc_25")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b51
    set_current_function("TK_mobnpc_setting_10")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15011), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_10

    CallFunction("chr_look_chr", [INT(65534), INT(15011), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b7b
    set_current_function("TK_mobnpc_setting_11")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_11

    CallFunction("chr_look_chr", [INT(65534), INT(15010), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ba5
    set_current_function("TK_mobnpc_setting_13")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_13

    CallFunction("chr_look_chr", [INT(65534), INT(15012), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21bcf
    set_current_function("TK_mobnpc_setting_14")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15012), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_14

    CallFunction("chr_look_chr", [INT(65534), INT(15012), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21bf9
    set_current_function("TK_mobnpc_setting_16")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_16

    CallFunction("chr_look_chr", [INT(65534), INT(15017), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21c23
    set_current_function("TK_mobnpc_setting_17")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_17

    CallFunction("chr_look_chr", [INT(65534), INT(15016), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21c4d
    set_current_function("TK_mobnpc_setting_18")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15019), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_18

    CallFunction("chr_look_chr", [INT(65534), INT(15019), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21c77
    set_current_function("TK_mobnpc_setting_19")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15018), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_19

    CallFunction("chr_look_chr", [INT(65534), INT(15018), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ca1
    set_current_function("TK_M3000_PMANAGER")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "At the very least, I'm glad this happened during our", UNDEF(0x0), INT(10), UNDEF(0x0), "semi-annual maintenance period, so there aren't any", UNDEF(0x0), INT(10), UNDEF(0x0), 'guests in the park.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Just who were all those people, though? They were', UNDEF(0x0), INT(10), UNDEF(0x0), 'moving in unison, almost like machines or', UNDEF(0x0), INT(10), UNDEF(0x0), 'something... It was uncanny.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'In any event, something unusual is clearly going on.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Please be careful in there!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(34844), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Oh, are you all here to help with monster', UNDEF(0x0), INT(10), UNDEF(0x0), 'extermination?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "We've got a particularly troublesome one lurking deep", UNDEF(0x0), INT(10), UNDEF(0x0), 'in the waterside area...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "It'd be a huge help if you could get rid of it for us!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Seems you managed to take care of that monster!', UNDEF(0x0), INT(10), UNDEF(0x0), 'Phew, you guys are lifesavers for sure!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The park will be closed for maintenance for a little', UNDEF(0x0), INT(10), UNDEF(0x0), "while starting tomorrow. It's a shame we couldn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'have the whole place open before then.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "We might have to wait a bit now, but I'll be sure to", UNDEF(0x0), INT(10), UNDEF(0x0), 'have the waterside area ready and waiting for the', UNDEF(0x0), INT(10), UNDEF(0x0), 'public when we reopen!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_M3000_PMANAGER

    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_26", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Pelo menos, fico feliz que isso tenha acontecido durante nosso', INT(10), 'período de manutenção semestral, então não tem nenhum', INT(10), 'visitante no parque.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Mas quem eram todas aquelas pessoas? Elas estavam', INT(10), 'se movendo em uníssono, quase como máquinas ou', INT(10), 'algo assim... Foi estranho.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'De qualquer forma, algo incomum está claramente acontecendo.', INT(10), 'Por favor, tenham cuidado lá dentro!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_27')

    Label("Loc_26")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_27", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("flag", [INT(34844)])
    JumpWhenFalse("Loc_28", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Ah, vocês estão todos aqui para ajudar com o extermínio', INT(10), 'de monstros?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Temos um particularmente problemático espreitando no fundo', INT(10), 'da área à beira da água...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Seria uma grande ajuda se vocês pudessem se livrar dele para nós!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_27')

    Label("Loc_28")

    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Parece que vocês conseguiram dar um jeito naquele monstro!', INT(10), 'Ufa, vocês salvaram a nossa pele, com certeza!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'O parque ficará fechado para manutenção por um tempinho', INT(10), 'começando amanhã. É uma pena que não conseguimos', INT(10), 'deixar o lugar todo aberto antes disso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5150), '<#E_0#M_0#B_0>', 'Talvez tenhamos que esperar um pouco agora, mas vou garantir', INT(10), 'que a área à beira da água esteja pronta e esperando pelo', INT(10), 'público quando reabrirmos!'])
    CallFunction("wait_prompt", [])

    Label("Loc_27")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21f3d
    set_current_function("TK_M3000_POLICE_M")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12883), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'The entrance to the park is this way. It will likely be', UNDEF(0x0), INT(10), UNDEF(0x0), 'some time before reinforcements arrive.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12883), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'All teams, pursue swiftly and with caution!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_M3000_POLICE_M

    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_29", LoadResult(0))
    CallFunction("talk_entry", [INT(65534), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12883), '<#E_2#M_2#B_0>', 'A entrada do parque é por aqui. Provavelmente vai levar', INT(10), 'algum tempo até os reforços chegarem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12883), '<#E_2#M_2#B_0>', 'Todas as equipes, persigam rapidamente e com cautela!'])
    CallFunction("wait_prompt", [])

    Label("Loc_29")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2200e
    set_current_function("TK_M3000_POLICE_W")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(32211), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12884), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "We'll stay here and serve as your contact point! Best", UNDEF(0x0), INT(10), UNDEF(0x0), 'of luck!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_M3000_POLICE_W

    CallFunction("flag", [INT(32211)])
    JumpWhenFalse("Loc_30", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12884), '<#E_2#M_2#B_0>', 'Ficaremos aqui e serviremos como seu ponto de contato! Boa', INT(10), 'sorte!'])
    CallFunction("wait_prompt", [])

    Label("Loc_30")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22090
    set_current_function("EV_02C_16_00_PEOPLE_RUN")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-16.12299346923828), UNDEF(0x0), FLOAT(39.55999755859375), UNDEF(0x0), FLOAT(307.68896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-7.36199951171875), UNDEF(0x0), FLOAT(39.662994384765625), UNDEF(0x0), FLOAT(272.1429443359375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-16.893997192382812), UNDEF(0x0), FLOAT(39.55499267578125), UNDEF(0x0), FLOAT(305.93701171875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-8.497997283935547), UNDEF(0x0), FLOAT(39.657989501953125), UNDEF(0x0), FLOAT(272.5999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-17.561996459960938), UNDEF(0x0), FLOAT(39.57398986816406), UNDEF(0x0), FLOAT(306.6859130859375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-9.164997100830078), UNDEF(0x0), FLOAT(39.62998962402344), UNDEF(0x0), FLOAT(273.3489990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-17.561996459960938), UNDEF(0x0), FLOAT(39.57398986816406), UNDEF(0x0), FLOAT(306.6859130859375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-16.371994018554688), UNDEF(0x0), FLOAT(39.558990478515625), UNDEF(0x0), FLOAT(307.1539306640625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-7.974998474121094), UNDEF(0x0), FLOAT(39.60198974609375), UNDEF(0x0), FLOAT(273.81689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-17.646995544433594), UNDEF(0x0), FLOAT(39.58299255371094), UNDEF(0x0), FLOAT(307.282958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-9.250999450683594), UNDEF(0x0), FLOAT(39.60099792480469), UNDEF(0x0), FLOAT(273.9459228515625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-16.841995239257812), UNDEF(0x0), FLOAT(39.57099914550781), UNDEF(0x0), FLOAT(307.637939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-8.445999145507812), UNDEF(0x0), FLOAT(39.57598876953125), UNDEF(0x0), FLOAT(274.3009033203125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-17.886993408203125), UNDEF(0x0), FLOAT(39.60499572753906), UNDEF(0x0), FLOAT(308.722900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-9.490997314453125), UNDEF(0x0), FLOAT(39.52799987792969), UNDEF(0x0), FLOAT(275.385986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlDash', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-18.749000549316406), UNDEF(0x0), FLOAT(39.631988525390625), UNDEF(0x0), FLOAT(309.3529052734375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-10.352996826171875), UNDEF(0x0), FLOAT(39.50498962402344), UNDEF(0x0), FLOAT(276.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160r', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-17.945999145507812), UNDEF(0x0), FLOAT(39.614990234375), UNDEF(0x0), FLOAT(309.573974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-9.549999237060547), UNDEF(0x0), FLOAT(39.4949951171875), UNDEF(0x0), FLOAT(276.2369384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160r', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-19.719993591308594), UNDEF(0x0), FLOAT(39.65998840332031), UNDEF(0x0), FLOAT(308.864013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-11.322998046875), UNDEF(0x0), FLOAT(39.53498840332031), UNDEF(0x0), FLOAT(275.5269775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlDash', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-17.67699432373047), UNDEF(0x0), FLOAT(39.61799621582031), UNDEF(0x0), FLOAT(310.48291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-9.088996887207031), UNDEF(0x0), FLOAT(39.46299743652344), UNDEF(0x0), FLOAT(277.261962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40309), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30040r', UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-18.566993713378906), UNDEF(0x0), FLOAT(39.64299011230469), UNDEF(0x0), FLOAT(310.7039794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-10.170997619628906), UNDEF(0x0), FLOAT(39.45500183105469), UNDEF(0x0), FLOAT(277.366943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlDash', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-19.45800018310547), UNDEF(0x0), FLOAT(39.67298889160156), UNDEF(0x0), FLOAT(310.7069091796875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-11.062000274658203), UNDEF(0x0), FLOAT(39.45799255371094), UNDEF(0x0), FLOAT(277.3699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlDash', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-20.27899932861328), UNDEF(0x0), FLOAT(39.69599914550781), UNDEF(0x0), FLOAT(310.2679443359375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-11.881999969482422), UNDEF(0x0), FLOAT(39.47499084472656), UNDEF(0x0), FLOAT(276.930908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30040r', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-18.33599853515625), UNDEF(0x0), FLOAT(39.64599609375), UNDEF(0x0), FLOAT(311.66796875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-9.939998626708984), UNDEF(0x0), FLOAT(39.42698669433594), UNDEF(0x0), FLOAT(278.3309326171875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160r', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-19.320999145507812), UNDEF(0x0), FLOAT(39.67900085449219), UNDEF(0x0), FLOAT(311.5889892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-10.924999237060547), UNDEF(0x0), FLOAT(39.425994873046875), UNDEF(0x0), FLOAT(278.251953125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160r', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-17.881996154785156), UNDEF(0x0), FLOAT(39.64399719238281), UNDEF(0x0), FLOAT(312.7169189453125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-11.71500015258789), UNDEF(0x0), FLOAT(39.391998291015625), UNDEF(0x0), FLOAT(279.4320068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(118), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlDash', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-16.95299530029297), UNDEF(0x0), FLOAT(39.62599182128906), UNDEF(0x0), FLOAT(313.2489013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-10.785999298095703), UNDEF(0x0), FLOAT(39.39299011230469), UNDEF(0x0), FLOAT(279.9639892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-25.462997436523438), UNDEF(0x0), FLOAT(39.9219970703125), UNDEF(0x0), FLOAT(313.8819580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-44.36799621582031), UNDEF(0x0), FLOAT(40.593994140625), UNDEF(0x0), FLOAT(305.4959716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-25.0469970703125), UNDEF(0x0), FLOAT(39.920989990234375), UNDEF(0x0), FLOAT(315.075927734375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-43.26399230957031), UNDEF(0x0), FLOAT(40.58399963378906), UNDEF(0x0), FLOAT(306.1129150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-24.21399688720703), UNDEF(0x0), FLOAT(39.87098693847656), UNDEF(0x0), FLOAT(314.39892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-43.089996337890625), UNDEF(0x0), FLOAT(40.592987060546875), UNDEF(0x0), FLOAT(305.054931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-23.61499786376953), UNDEF(0x0), FLOAT(39.86199951171875), UNDEF(0x0), FLOAT(315.4119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-41.970001220703125), UNDEF(0x0), FLOAT(40.55198669433594), UNDEF(0x0), FLOAT(305.4158935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-24.524993896484375), UNDEF(0x0), FLOAT(39.91099548339844), UNDEF(0x0), FLOAT(316.0579833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-42.222991943359375), UNDEF(0x0), FLOAT(40.63600158691406), UNDEF(0x0), FLOAT(306.5029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-22.82799530029297), UNDEF(0x0), FLOAT(39.83000183105469), UNDEF(0x0), FLOAT(314.906005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-41.71598815917969), UNDEF(0x0), FLOAT(40.57598876953125), UNDEF(0x0), FLOAT(304.5150146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-23.357994079589844), UNDEF(0x0), FLOAT(39.8699951171875), UNDEF(0x0), FLOAT(316.544921875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-41.0260009765625), UNDEF(0x0), FLOAT(40.589996337890625), UNDEF(0x0), FLOAT(306.093994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-22.516998291015625), UNDEF(0x0), FLOAT(39.83399963378906), UNDEF(0x0), FLOAT(315.989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-40.76499938964844), UNDEF(0x0), FLOAT(40.52198791503906), UNDEF(0x0), FLOAT(305.1209716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-22.482994079589844), UNDEF(0x0), FLOAT(39.85499572753906), UNDEF(0x0), FLOAT(317.6658935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-39.62799072265625), UNDEF(0x0), FLOAT(40.584991455078125), UNDEF(0x0), FLOAT(306.3529052734375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-21.48999786376953), UNDEF(0x0), FLOAT(39.81599426269531), UNDEF(0x0), FLOAT(316.993896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-39.33099365234375), UNDEF(0x0), FLOAT(40.48399353027344), UNDEF(0x0), FLOAT(305.19091796875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

#Instructions EV_02C_16_00_PEOPLE_RUN

    CallFunction("chr_look_reset", [INT(5258), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(5258)])
    CallFunction("chr_curve_add", [INT(5258), FLOAT(-16.12299346923828), FLOAT(39.55999755859375), FLOAT(307.68896484375)])
    CallFunction("chr_curve_add", [INT(5258), FLOAT(-7.36199951171875), FLOAT(39.662994384765625), FLOAT(272.1429443359375)])
    CallFunction("chr_curve_to", [INT(5258), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(11090), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(11090)])
    CallFunction("chr_curve_add", [INT(11090), FLOAT(-16.893997192382812), FLOAT(39.55499267578125), FLOAT(305.93701171875)])
    CallFunction("chr_curve_add", [INT(11090), FLOAT(-8.497997283935547), FLOAT(39.657989501953125), FLOAT(272.5999755859375)])
    CallFunction("chr_curve_to", [INT(11090), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40311), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40311)])
    CallFunction("chr_curve_add", [INT(40311), FLOAT(-17.561996459960938), FLOAT(39.57398986816406), FLOAT(306.6859130859375)])
    CallFunction("chr_curve_add", [INT(40311), FLOAT(-9.164997100830078), FLOAT(39.62998962402344), FLOAT(273.3489990234375)])
    CallFunction("chr_curve_to", [INT(40311), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(106), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(106)])
    CallFunction("chr_curve_add", [INT(106), FLOAT(-17.561996459960938), FLOAT(39.57398986816406), FLOAT(306.6859130859375)])
    CallFunction("chr_curve_add", [INT(106), FLOAT(-16.371994018554688), FLOAT(39.558990478515625), FLOAT(307.1539306640625)])
    CallFunction("chr_curve_add", [INT(106), FLOAT(-7.974998474121094), FLOAT(39.60198974609375), FLOAT(273.81689453125)])
    CallFunction("chr_curve_to", [INT(106), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(40312), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40312)])
    CallFunction("chr_curve_add", [INT(40312), FLOAT(-17.646995544433594), FLOAT(39.58299255371094), FLOAT(307.282958984375)])
    CallFunction("chr_curve_add", [INT(40312), FLOAT(-9.250999450683594), FLOAT(39.60099792480469), FLOAT(273.9459228515625)])
    CallFunction("chr_curve_to", [INT(40312), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(5351), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(5351)])
    CallFunction("chr_curve_add", [INT(5351), FLOAT(-16.841995239257812), FLOAT(39.57099914550781), FLOAT(307.637939453125)])
    CallFunction("chr_curve_add", [INT(5351), FLOAT(-8.445999145507812), FLOAT(39.57598876953125), FLOAT(274.3009033203125)])
    CallFunction("chr_curve_to", [INT(5351), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40301), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40301)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(-17.886993408203125), FLOAT(39.60499572753906), FLOAT(308.722900390625)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(-9.490997314453125), FLOAT(39.52799987792969), FLOAT(275.385986328125)])
    CallFunction("chr_curve_to", [INT(40301), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvGunBtlDash', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40306), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40306)])
    CallFunction("chr_curve_add", [INT(40306), FLOAT(-18.749000549316406), FLOAT(39.631988525390625), FLOAT(309.3529052734375)])
    CallFunction("chr_curve_add", [INT(40306), FLOAT(-10.352996826171875), FLOAT(39.50498962402344), FLOAT(276.0159912109375)])
    CallFunction("chr_curve_to", [INT(40306), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEv30160r', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40302)])
    CallFunction("chr_curve_add", [INT(40302), FLOAT(-17.945999145507812), FLOAT(39.614990234375), FLOAT(309.573974609375)])
    CallFunction("chr_curve_add", [INT(40302), FLOAT(-9.549999237060547), FLOAT(39.4949951171875), FLOAT(276.2369384765625)])
    CallFunction("chr_curve_to", [INT(40302), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEv30160r', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40303), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40303)])
    CallFunction("chr_curve_add", [INT(40303), FLOAT(-19.719993591308594), FLOAT(39.65998840332031), FLOAT(308.864013671875)])
    CallFunction("chr_curve_add", [INT(40303), FLOAT(-11.322998046875), FLOAT(39.53498840332031), FLOAT(275.5269775390625)])
    CallFunction("chr_curve_to", [INT(40303), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvGunBtlDash', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_reset", [INT(40309), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40309)])
    CallFunction("chr_curve_add", [INT(40309), FLOAT(-17.67699432373047), FLOAT(39.61799621582031), FLOAT(310.48291015625)])
    CallFunction("chr_curve_add", [INT(40309), FLOAT(-9.088996887207031), FLOAT(39.46299743652344), FLOAT(277.261962890625)])
    CallFunction("chr_curve_to", [INT(40309), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40309), INT(2), 'AniEv30040r'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40305), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40305)])
    CallFunction("chr_curve_add", [INT(40305), FLOAT(-18.566993713378906), FLOAT(39.64299011230469), FLOAT(310.7039794921875)])
    CallFunction("chr_curve_add", [INT(40305), FLOAT(-10.170997619628906), FLOAT(39.45500183105469), FLOAT(277.366943359375)])
    CallFunction("chr_curve_to", [INT(40305), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEvGunBtlDash', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_reset", [INT(40307), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40307)])
    CallFunction("chr_curve_add", [INT(40307), FLOAT(-19.45800018310547), FLOAT(39.67298889160156), FLOAT(310.7069091796875)])
    CallFunction("chr_curve_add", [INT(40307), FLOAT(-11.062000274658203), FLOAT(39.45799255371094), FLOAT(277.3699951171875)])
    CallFunction("chr_curve_to", [INT(40307), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvGunBtlDash', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40310), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40310)])
    CallFunction("chr_curve_add", [INT(40310), FLOAT(-20.27899932861328), FLOAT(39.69599914550781), FLOAT(310.2679443359375)])
    CallFunction("chr_curve_add", [INT(40310), FLOAT(-11.881999969482422), FLOAT(39.47499084472656), FLOAT(276.930908203125)])
    CallFunction("chr_curve_to", [INT(40310), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40310), INT(2), 'AniEv30040r', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40308), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40308)])
    CallFunction("chr_curve_add", [INT(40308), FLOAT(-18.33599853515625), FLOAT(39.64599609375), FLOAT(311.66796875)])
    CallFunction("chr_curve_add", [INT(40308), FLOAT(-9.939998626708984), FLOAT(39.42698669433594), FLOAT(278.3309326171875)])
    CallFunction("chr_curve_to", [INT(40308), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEv30160r', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_reset", [INT(40304), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40304)])
    CallFunction("chr_curve_add", [INT(40304), FLOAT(-19.320999145507812), FLOAT(39.67900085449219), FLOAT(311.5889892578125)])
    CallFunction("chr_curve_add", [INT(40304), FLOAT(-10.924999237060547), FLOAT(39.425994873046875), FLOAT(278.251953125)])
    CallFunction("chr_curve_to", [INT(40304), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEv30160r', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(118), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(118)])
    CallFunction("chr_curve_add", [INT(118), FLOAT(-17.881996154785156), FLOAT(39.64399719238281), FLOAT(312.7169189453125)])
    CallFunction("chr_curve_add", [INT(118), FLOAT(-11.71500015258789), FLOAT(39.391998291015625), FLOAT(279.4320068359375)])
    CallFunction("chr_curve_to", [INT(118), FLOAT(4.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(118), INT(2), 'AniEvGunBtlDash', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(119), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(119)])
    CallFunction("chr_curve_add", [INT(119), FLOAT(-16.95299530029297), FLOAT(39.62599182128906), FLOAT(313.2489013671875)])
    CallFunction("chr_curve_add", [INT(119), FLOAT(-10.785999298095703), FLOAT(39.39299011230469), FLOAT(279.9639892578125)])
    CallFunction("chr_curve_to", [INT(119), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40453), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40453)])
    CallFunction("chr_curve_add", [INT(40453), FLOAT(-25.462997436523438), FLOAT(39.9219970703125), FLOAT(313.8819580078125)])
    CallFunction("chr_curve_add", [INT(40453), FLOAT(-44.36799621582031), FLOAT(40.593994140625), FLOAT(305.4959716796875)])
    CallFunction("chr_curve_to", [INT(40453), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40458), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40458)])
    CallFunction("chr_curve_add", [INT(40458), FLOAT(-25.0469970703125), FLOAT(39.920989990234375), FLOAT(315.075927734375)])
    CallFunction("chr_curve_add", [INT(40458), FLOAT(-43.26399230957031), FLOAT(40.58399963378906), FLOAT(306.1129150390625)])
    CallFunction("chr_curve_to", [INT(40458), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40456), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40456)])
    CallFunction("chr_curve_add", [INT(40456), FLOAT(-24.21399688720703), FLOAT(39.87098693847656), FLOAT(314.39892578125)])
    CallFunction("chr_curve_add", [INT(40456), FLOAT(-43.089996337890625), FLOAT(40.592987060546875), FLOAT(305.054931640625)])
    CallFunction("chr_curve_to", [INT(40456), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(40451), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40451)])
    CallFunction("chr_curve_add", [INT(40451), FLOAT(-23.61499786376953), FLOAT(39.86199951171875), FLOAT(315.4119873046875)])
    CallFunction("chr_curve_add", [INT(40451), FLOAT(-41.970001220703125), FLOAT(40.55198669433594), FLOAT(305.4158935546875)])
    CallFunction("chr_curve_to", [INT(40451), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40457), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40457)])
    CallFunction("chr_curve_add", [INT(40457), FLOAT(-24.524993896484375), FLOAT(39.91099548339844), FLOAT(316.0579833984375)])
    CallFunction("chr_curve_add", [INT(40457), FLOAT(-42.222991943359375), FLOAT(40.63600158691406), FLOAT(306.5029296875)])
    CallFunction("chr_curve_to", [INT(40457), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40452), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40452)])
    CallFunction("chr_curve_add", [INT(40452), FLOAT(-22.82799530029297), FLOAT(39.83000183105469), FLOAT(314.906005859375)])
    CallFunction("chr_curve_add", [INT(40452), FLOAT(-41.71598815917969), FLOAT(40.57598876953125), FLOAT(304.5150146484375)])
    CallFunction("chr_curve_to", [INT(40452), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_reset", [INT(40454), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40454)])
    CallFunction("chr_curve_add", [INT(40454), FLOAT(-23.357994079589844), FLOAT(39.8699951171875), FLOAT(316.544921875)])
    CallFunction("chr_curve_add", [INT(40454), FLOAT(-41.0260009765625), FLOAT(40.589996337890625), FLOAT(306.093994140625)])
    CallFunction("chr_curve_to", [INT(40454), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40455), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40455)])
    CallFunction("chr_curve_add", [INT(40455), FLOAT(-22.516998291015625), FLOAT(39.83399963378906), FLOAT(315.989990234375)])
    CallFunction("chr_curve_add", [INT(40455), FLOAT(-40.76499938964844), FLOAT(40.52198791503906), FLOAT(305.1209716796875)])
    CallFunction("chr_curve_to", [INT(40455), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40459), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40459)])
    CallFunction("chr_curve_add", [INT(40459), FLOAT(-22.482994079589844), FLOAT(39.85499572753906), FLOAT(317.6658935546875)])
    CallFunction("chr_curve_add", [INT(40459), FLOAT(-39.62799072265625), FLOAT(40.584991455078125), FLOAT(306.3529052734375)])
    CallFunction("chr_curve_to", [INT(40459), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(40460), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40460)])
    CallFunction("chr_curve_add", [INT(40460), FLOAT(-21.48999786376953), FLOAT(39.81599426269531), FLOAT(316.993896484375)])
    CallFunction("chr_curve_add", [INT(40460), FLOAT(-39.33099365234375), FLOAT(40.48399353027344), FLOAT(305.19091796875)])
    CallFunction("chr_curve_to", [INT(40460), FLOAT(4.0), INT(2), INT(4194304)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23683
    set_current_function("EV_02C_16_00")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(531), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.285995483398438), UNDEF(0x0), FLOAT(41.618988037109375), UNDEF(0x0), FLOAT(394.4609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.617996215820312), UNDEF(0x0), FLOAT(41.00599670410156), UNDEF(0x0), FLOAT(387.4609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_0063', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'vis3_0063_01', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_020', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0660', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0660_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0660', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0660_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0660', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr0661', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr0661_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr0660', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5660', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr5660_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), 'chr0830', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), 'chr0835', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0795_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0795_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0795_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), 'chr0795_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), 'chr0795_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), 'vcar070', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), 'vcar070', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), 'vcar026', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), 'vcar026', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), 'vcar026', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), 'vcar026', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), 'vcar026', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), 'vcar023', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), 'vcar023', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), 'vcar023', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), 'vbike041', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), 'chr5113_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Police Officer', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Police Officer', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'Heiyue Member', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'Heiyue Member', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55185', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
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
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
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
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40461), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.049999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40462), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40463), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0299997329711914), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40464), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0199999809265137), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40465), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightElbowRoll', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftElbowRoll', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftForeArm', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightForeArm', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftArm', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightArm', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), '', UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0059999991208314896), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), '', UNDEF(0x0), INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5439999103546143), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv78085', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv78085', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(-17.665000915527344), UNDEF(0x0), FLOAT(42.19499206542969), UNDEF(0x0), FLOAT(427.6729736328125), UNDEF(0x0), FLOAT(197.87896728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-12.284000396728516), UNDEF(0x0), FLOAT(42.18299865722656), UNDEF(0x0), FLOAT(438.4859619140625), UNDEF(0x0), FLOAT(209.9129638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-18.62999725341797), UNDEF(0x0), FLOAT(42.22200012207031), UNDEF(0x0), FLOAT(415.9189453125), UNDEF(0x0), FLOAT(189.343994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-17.108993530273438), UNDEF(0x0), FLOAT(42.345001220703125), UNDEF(0x0), FLOAT(423.927001953125), UNDEF(0x0), FLOAT(194.531982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-22.25499725341797), UNDEF(0x0), FLOAT(42.11299133300781), UNDEF(0x0), FLOAT(418.095947265625), UNDEF(0x0), FLOAT(187.6099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(-22.376998901367188), UNDEF(0x0), FLOAT(42.42900085449219), UNDEF(0x0), FLOAT(425.472900390625), UNDEF(0x0), FLOAT(194.75396728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-16.266998291015625), UNDEF(0x0), FLOAT(42.40199279785156), UNDEF(0x0), FLOAT(437.8428955078125), UNDEF(0x0), FLOAT(205.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(-11.807998657226562), UNDEF(0x0), FLOAT(42.183990478515625), UNDEF(0x0), FLOAT(442.7469482421875), UNDEF(0x0), FLOAT(214.41400146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-6.62299919128418), UNDEF(0x0), FLOAT(42.26499938964844), UNDEF(0x0), FLOAT(446.6759033203125), UNDEF(0x0), FLOAT(217.14495849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), FLOAT(-17.154998779296875), UNDEF(0x0), FLOAT(42.16600036621094), UNDEF(0x0), FLOAT(431.06396484375), UNDEF(0x0), FLOAT(203.92498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), FLOAT(-8.3489990234375), UNDEF(0x0), FLOAT(42.22698974609375), UNDEF(0x0), FLOAT(450.4869384765625), UNDEF(0x0), FLOAT(212.7239990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), FLOAT(-12.125999450683594), UNDEF(0x0), FLOAT(42.23799133300781), UNDEF(0x0), FLOAT(436.0), UNDEF(0x0), FLOAT(205.0899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.76499938964844), UNDEF(0x0), FLOAT(387.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.76499938964844), UNDEF(0x0), FLOAT(387.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-24.893997192382812), UNDEF(0x0), FLOAT(40.207000732421875), UNDEF(0x0), FLOAT(387.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.22599792480469), UNDEF(0x0), FLOAT(387.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-24.393997192382812), UNDEF(0x0), FLOAT(40.240997314453125), UNDEF(0x0), FLOAT(388.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-23.893997192382812), UNDEF(0x0), FLOAT(40.2869873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-23.393997192382812), UNDEF(0x0), FLOAT(40.25099182128906), UNDEF(0x0), FLOAT(388.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-25.393997192382812), UNDEF(0x0), FLOAT(40.25799560546875), UNDEF(0x0), FLOAT(388.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-22.393997192382812), UNDEF(0x0), FLOAT(40.938995361328125), UNDEF(0x0), FLOAT(388.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-22.893997192382812), UNDEF(0x0), FLOAT(40.30198669433594), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-21.893997192382812), UNDEF(0x0), FLOAT(40.925994873046875), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-24.893997192382812), UNDEF(0x0), FLOAT(40.292999267578125), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-25.893997192382812), UNDEF(0x0), FLOAT(40.31498718261719), UNDEF(0x0), FLOAT(389.85498046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(-12.801998138427734), UNDEF(0x0), FLOAT(39.72599792480469), UNDEF(0x0), FLOAT(321.2340087890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), FLOAT(-11.866996765136719), UNDEF(0x0), FLOAT(39.72499084472656), UNDEF(0x0), FLOAT(320.7939453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), FLOAT(-10.822998046875), UNDEF(0x0), FLOAT(39.74299621582031), UNDEF(0x0), FLOAT(321.219970703125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), FLOAT(-12.1719970703125), UNDEF(0x0), FLOAT(39.73699951171875), UNDEF(0x0), FLOAT(321.992919921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), FLOAT(-11.31399917602539), UNDEF(0x0), FLOAT(39.743988037109375), UNDEF(0x0), FLOAT(321.8729248046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), FLOAT(-14.262996673583984), UNDEF(0x0), FLOAT(39.81498718261719), UNDEF(0x0), FLOAT(340.7269287109375), UNDEF(0x0), FLOAT(165.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.53699493408203), UNDEF(0x0), FLOAT(41.42498779296875), UNDEF(0x0), FLOAT(394.2769775390625), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(-21.696998596191406), UNDEF(0x0), FLOAT(42.063995361328125), UNDEF(0x0), FLOAT(415.1739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(-19.54999542236328), UNDEF(0x0), FLOAT(41.45298767089844), UNDEF(0x0), FLOAT(400.8629150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(-19.4949951171875), UNDEF(0x0), FLOAT(40.09098815917969), UNDEF(0x0), FLOAT(380.333984375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-16.093994140625), UNDEF(0x0), FLOAT(42.18299865722656), UNDEF(0x0), FLOAT(431.8629150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-22.26099395751953), UNDEF(0x0), FLOAT(42.03900146484375), UNDEF(0x0), FLOAT(413.06689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-19.57799530029297), UNDEF(0x0), FLOAT(41.06498718261719), UNDEF(0x0), FLOAT(396.8409423828125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-20.457000732421875), UNDEF(0x0), FLOAT(40.04499816894531), UNDEF(0x0), FLOAT(378.1009521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(9.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43000), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(40190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5224), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'July 10th, 5:50PM', UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(-21.16399383544922), UNDEF(0x0), FLOAT(40.2449951171875), UNDEF(0x0), FLOAT(382.3929443359375), UNDEF(0x0), FLOAT(187.8499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-21.27599334716797), UNDEF(0x0), FLOAT(40.532989501953125), UNDEF(0x0), FLOAT(386.64794921875), UNDEF(0x0), FLOAT(209.37896728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.518997192382812), UNDEF(0x0), FLOAT(40.11799621582031), UNDEF(0x0), FLOAT(377.8699951171875), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-15.652999877929688), UNDEF(0x0), FLOAT(40.10198974609375), UNDEF(0x0), FLOAT(378.0880126953125), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-17.995994567871094), UNDEF(0x0), FLOAT(40.14599609375), UNDEF(0x0), FLOAT(377.6229248046875), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-13.7969970703125), UNDEF(0x0), FLOAT(40.07398986816406), UNDEF(0x0), FLOAT(378.532958984375), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-17.782997131347656), UNDEF(0x0), FLOAT(40.16400146484375), UNDEF(0x0), FLOAT(379.3509521484375), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-12.784000396728516), UNDEF(0x0), FLOAT(40.05999755859375), UNDEF(0x0), FLOAT(378.4110107421875), UNDEF(0x0), FLOAT(167.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-14.463996887207031), UNDEF(0x0), FLOAT(40.05198669433594), UNDEF(0x0), FLOAT(378.968994140625), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-16.733993530273438), UNDEF(0x0), FLOAT(40.15699768066406), UNDEF(0x0), FLOAT(377.6119384765625), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-16.453994750976562), UNDEF(0x0), FLOAT(40.08299255371094), UNDEF(0x0), FLOAT(380.54296875), UNDEF(0x0), FLOAT(137.927001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-16.982994079589844), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(379.408935546875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.697998046875), UNDEF(0x0), FLOAT(40.128997802734375), UNDEF(0x0), FLOAT(380.18994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-14.479999542236328), UNDEF(0x0), FLOAT(40.71299743652344), UNDEF(0x0), FLOAT(364.1968994140625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-17.695999145507812), UNDEF(0x0), FLOAT(40.13499450683594), UNDEF(0x0), FLOAT(378.77099609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-15.403999328613281), UNDEF(0x0), FLOAT(40.0469970703125), UNDEF(0x0), FLOAT(379.3709716796875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(171.489990234375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.454998016357422), UNDEF(0x0), FLOAT(41.305999755859375), UNDEF(0x0), FLOAT(378.1019287109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.404998779296875), UNDEF(0x0), FLOAT(-53.30198669433594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6969995498657227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.991999626159668), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "The hell's going on here...?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Look at all these cars...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-15.474998474121094), UNDEF(0x0), FLOAT(40.01399230957031), UNDEF(0x0), FLOAT(371.9208984375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-18.225997924804688), UNDEF(0x0), FLOAT(40.02299499511719), UNDEF(0x0), FLOAT(373.2469482421875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.51799774169922), UNDEF(0x0), FLOAT(41.41499328613281), UNDEF(0x0), FLOAT(367.845947265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.726997375488281), UNDEF(0x0), FLOAT(42.30299377441406), UNDEF(0x0), FLOAT(384.302978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.946998596191406), UNDEF(0x0), FLOAT(40.45500183105469), UNDEF(0x0), FLOAT(366.3819580078125), UNDEF(0x0), INT(7), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-16.982994079589844), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(377.8900146484375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.363998413085938), UNDEF(0x0), FLOAT(40.01899719238281), UNDEF(0x0), FLOAT(377.221923828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousa', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-50), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.9949951171875), UNDEF(0x0), FLOAT(41.235992431640625), UNDEF(0x0), FLOAT(373.60595703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.0739994049072266), UNDEF(0x0), FLOAT(25.044998168945312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9839997291564941), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-25), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82015', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'There are exactly thirty here. Exactly how many we', UNDEF(0x0), INT(10), UNDEF(0x0), 'were tracking.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.417999267578125), UNDEF(0x0), FLOAT(41.48399353027344), UNDEF(0x0), FLOAT(378.8629150390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.513999938964844), UNDEF(0x0), FLOAT(34.80499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0679998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-16.982994079589844), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(377.8900146484375), UNDEF(0x0), FLOAT(157.79296875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "A biometric scan yielded no results. I don't believe", UNDEF(0x0), INT(10), UNDEF(0x0), 'anyone is still here in the cars.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.01799774169922), UNDEF(0x0), FLOAT(41.451995849609375), UNDEF(0x0), FLOAT(377.9359130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.40599989891052246), UNDEF(0x0), FLOAT(-125.03500366210938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1040000915527344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-0.559999942779541), UNDEF(0x0), FLOAT(40.00898742675781), UNDEF(0x0), FLOAT(354.283935546875), UNDEF(0x0), FLOAT(325.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41077), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(64), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(44906), UNDEF(0x0), 'Conducting mid-range search... Only one lifeform', UNDEF(0x0), INT(10), UNDEF(0x0), 'detected within a 200 arge radius.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(64), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(64), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[#70sFE[autoEE]]#M_2#B_0><K>', UNDEF(0x0), 'Huh? Just one?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "Y-You're all here?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-1.3979997634887695), UNDEF(0x0), FLOAT(40.00898742675781), UNDEF(0x0), FLOAT(355.48291015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7709999084472656), UNDEF(0x0), FLOAT(41.688995361328125), UNDEF(0x0), FLOAT(355.4119873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3869996070861816), UNDEF(0x0), FLOAT(41.19499206542969), UNDEF(0x0), FLOAT(357.117919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.484999656677246), UNDEF(0x0), FLOAT(41.52699279785156), UNDEF(0x0), FLOAT(355.3709716796875), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(5150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.078998565673828), UNDEF(0x0), FLOAT(41.41099548339844), UNDEF(0x0), FLOAT(373.4659423828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.295999526977539), UNDEF(0x0), FLOAT(-91.90899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.344999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.666000366210938), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(374.81689453125), UNDEF(0x0), FLOAT(154.7769775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-13.430999755859375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(374.2879638671875), UNDEF(0x0), FLOAT(134.0419921875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.591999053955078), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(373.0899658203125), UNDEF(0x0), FLOAT(96.17999267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-11.944000244140625), UNDEF(0x0), FLOAT(40.00799560546875), UNDEF(0x0), FLOAT(375.47998046875), UNDEF(0x0), FLOAT(171.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.358997344970703), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(374.239990234375), UNDEF(0x0), FLOAT(120.948974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-11.036998748779297), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(374.9849853515625), UNDEF(0x0), FLOAT(191.760986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-12.611000061035156), UNDEF(0x0), FLOAT(40.00799560546875), UNDEF(0x0), FLOAT(375.9158935546875), UNDEF(0x0), FLOAT(166.19195556640625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-13.543998718261719), UNDEF(0x0), FLOAT(40.00299072265625), UNDEF(0x0), FLOAT(375.1689453125), UNDEF(0x0), FLOAT(144.375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.782997131347656), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(373.554931640625), UNDEF(0x0), FLOAT(102.75799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-15.093997955322266), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(374.9139404296875), UNDEF(0x0), FLOAT(123.0479736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-15.722999572753906), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(373.68701171875), UNDEF(0x0), FLOAT(122.88400268554688), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-11.251998901367188), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(371.89794921875), UNDEF(0x0), FLOAT(329.10498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(5150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-12.04800033569336), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(373.22900390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), "I'm glad you're safe, sir!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), '#E[9]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.160999298095703), UNDEF(0x0), FLOAT(41.52699279785156), UNDEF(0x0), FLOAT(373.2340087890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.8639984130859375), UNDEF(0x0), FLOAT(162.09100341796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3409996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'Yes, thanks to your warning. I just barely had time to', UNDEF(0x0), INT(10), UNDEF(0x0), 'find a place to hide.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5150), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'When that group got here, they headed straight to', UNDEF(0x0), INT(10), UNDEF(0x0), 'the gate and forced it open.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.069999694824219), UNDEF(0x0), FLOAT(40.25498962402344), UNDEF(0x0), FLOAT(343.222900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.770999908447266), UNDEF(0x0), FLOAT(40.71099853515625), UNDEF(0x0), FLOAT(350.679931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.904998779296875), UNDEF(0x0), FLOAT(41.26300048828125), UNDEF(0x0), FLOAT(342.8089599609375), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.37099838256836), UNDEF(0x0), FLOAT(41.27398681640625), UNDEF(0x0), FLOAT(343.1119384765625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_E#M_2#B_0><K>', UNDEF(0x0), 'Not by hand, surely...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'Assuming none of them were martial artists trained in', UNDEF(0x0), INT(10), UNDEF(0x0), 'chi use, then their hands are likely badly damaged', UNDEF(0x0), INT(10), UNDEF(0x0), 'now.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.673999786376953), UNDEF(0x0), FLOAT(41.57099914550781), UNDEF(0x0), FLOAT(374.7340087890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.26399993896484375), UNDEF(0x0), FLOAT(-88.38897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1770000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.67300033569336), UNDEF(0x0), FLOAT(41.572998046875), UNDEF(0x0), FLOAT(374.783935546875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41085), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41096), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41096), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3#30w2[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(345.7889404296875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(351.0880126953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(352.4879150390625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(336.94091796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(352.743896484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(353.8939208984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(348.534912109375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(341.908935546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(350.406005859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(357.2879638671875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-16.610000610351562), UNDEF(0x0), FLOAT(41.90199279785156), UNDEF(0x0), FLOAT(392.9649658203125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(350.158935546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.116996765136719), UNDEF(0x0), FLOAT(41.48899841308594), UNDEF(0x0), FLOAT(375.117919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.395000457763672), UNDEF(0x0), FLOAT(41.865997314453125), UNDEF(0x0), FLOAT(370.740966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.666999816894531), UNDEF(0x0), FLOAT(41.805999755859375), UNDEF(0x0), FLOAT(375.2689208984375), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(40523), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-19.044998168945312), UNDEF(0x0), FLOAT(42.22200012207031), UNDEF(0x0), FLOAT(413.39794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-15.632999420166016), UNDEF(0x0), FLOAT(41.01399230957031), UNDEF(0x0), FLOAT(396.177001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-7.917999267578125), UNDEF(0x0), FLOAT(40.412994384765625), UNDEF(0x0), FLOAT(381.64892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-22.61699676513672), UNDEF(0x0), FLOAT(42.06199645996094), UNDEF(0x0), FLOAT(415.385009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-20.25499725341797), UNDEF(0x0), FLOAT(41.08099365234375), UNDEF(0x0), FLOAT(395.8079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-11.785999298095703), UNDEF(0x0), FLOAT(40.24299621582031), UNDEF(0x0), FLOAT(382.282958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-17.66699981689453), UNDEF(0x0), FLOAT(42.22200012207031), UNDEF(0x0), FLOAT(421.77392578125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-17.587997436523438), UNDEF(0x0), FLOAT(41.76399230957031), UNDEF(0x0), FLOAT(403.366943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-9.891998291015625), UNDEF(0x0), FLOAT(40.467987060546875), UNDEF(0x0), FLOAT(386.4429931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(-22.797996520996094), UNDEF(0x0), FLOAT(42.38800048828125), UNDEF(0x0), FLOAT(423.8729248046875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(-22.070999145507812), UNDEF(0x0), FLOAT(41.66899108886719), UNDEF(0x0), FLOAT(403.5789794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(-15.597000122070312), UNDEF(0x0), FLOAT(40.105987548828125), UNDEF(0x0), FLOAT(381.1009521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), FLOAT(-18.727996826171875), UNDEF(0x0), FLOAT(42.19499206542969), UNDEF(0x0), FLOAT(427.5198974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), FLOAT(-20.508995056152344), UNDEF(0x0), FLOAT(41.93699645996094), UNDEF(0x0), FLOAT(408.804931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), FLOAT(-14.25899887084961), UNDEF(0x0), FLOAT(40.46299743652344), UNDEF(0x0), FLOAT(387.179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), FLOAT(-14.48699951171875), UNDEF(0x0), FLOAT(42.24198913574219), UNDEF(0x0), FLOAT(430.9569091796875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), FLOAT(-18.91899871826172), UNDEF(0x0), FLOAT(42.197998046875), UNDEF(0x0), FLOAT(415.762939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), FLOAT(-13.09499740600586), UNDEF(0x0), FLOAT(40.717987060546875), UNDEF(0x0), FLOAT(392.02294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-17.826995849609375), UNDEF(0x0), FLOAT(42.4119873046875), UNDEF(0x0), FLOAT(434.5189208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-21.29399871826172), UNDEF(0x0), FLOAT(42.06298828125), UNDEF(0x0), FLOAT(415.81591796875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-17.506996154785156), UNDEF(0x0), FLOAT(40.6510009765625), UNDEF(0x0), FLOAT(388.3629150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(-15.161998748779297), UNDEF(0x0), FLOAT(42.188995361328125), UNDEF(0x0), FLOAT(434.3629150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(-18.91899871826172), UNDEF(0x0), FLOAT(42.149993896484375), UNDEF(0x0), FLOAT(422.0150146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(-16.968994140625), UNDEF(0x0), FLOAT(40.82798767089844), UNDEF(0x0), FLOAT(394.3179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-13.833999633789062), UNDEF(0x0), FLOAT(42.26499938964844), UNDEF(0x0), FLOAT(431.6409912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-18.833999633789062), UNDEF(0x0), FLOAT(42.201995849609375), UNDEF(0x0), FLOAT(416.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-15.194999694824219), UNDEF(0x0), FLOAT(41.447998046875), UNDEF(0x0), FLOAT(399.3900146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-13.833999633789062), UNDEF(0x0), FLOAT(42.26499938964844), UNDEF(0x0), FLOAT(431.6409912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-18.833999633789062), UNDEF(0x0), FLOAT(42.201995849609375), UNDEF(0x0), FLOAT(416.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-15.194999694824219), UNDEF(0x0), FLOAT(41.447998046875), UNDEF(0x0), FLOAT(399.3900146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), FLOAT(-15.12399673461914), UNDEF(0x0), FLOAT(42.20500183105469), UNDEF(0x0), FLOAT(434.9459228515625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), FLOAT(-22.060997009277344), UNDEF(0x0), FLOAT(42.08599853515625), UNDEF(0x0), FLOAT(419.8948974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), FLOAT(-19.53699493408203), UNDEF(0x0), FLOAT(41.20298767089844), UNDEF(0x0), FLOAT(399.18798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.380996704101562), UNDEF(0x0), FLOAT(41.468994140625), UNDEF(0x0), FLOAT(375.3369140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.668999671936035), UNDEF(0x0), FLOAT(-150.69097900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9389996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-9.403999328613281), UNDEF(0x0), FLOAT(40.23199462890625), UNDEF(0x0), FLOAT(379.7659912109375), UNDEF(0x0), FLOAT(213.031005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-13.166000366210938), UNDEF(0x0), FLOAT(40.13099670410156), UNDEF(0x0), FLOAT(380.9189453125), UNDEF(0x0), FLOAT(162.115966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-12.845996856689453), UNDEF(0x0), FLOAT(40.11698913574219), UNDEF(0x0), FLOAT(380.1448974609375), UNDEF(0x0), FLOAT(172.19598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-5.802999496459961), UNDEF(0x0), FLOAT(40.355987548828125), UNDEF(0x0), FLOAT(380.2919921875), UNDEF(0x0), FLOAT(232.093994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-6.597999572753906), UNDEF(0x0), FLOAT(40.571990966796875), UNDEF(0x0), FLOAT(382.8409423828125), UNDEF(0x0), FLOAT(161.553955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-9.784000396728516), UNDEF(0x0), FLOAT(40.3489990234375), UNDEF(0x0), FLOAT(382.159912109375), UNDEF(0x0), FLOAT(174.00994873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-13.303997039794922), UNDEF(0x0), FLOAT(40.16899108886719), UNDEF(0x0), FLOAT(382.10400390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-13.006999969482422), UNDEF(0x0), FLOAT(40.162994384765625), UNDEF(0x0), FLOAT(381.593994140625), UNDEF(0x0), FLOAT(164.71295166015625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-16.807998657226562), UNDEF(0x0), FLOAT(40.07398986816406), UNDEF(0x0), FLOAT(380.1429443359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-17.583999633789062), UNDEF(0x0), FLOAT(40.072998046875), UNDEF(0x0), FLOAT(379.552978515625), UNDEF(0x0), FLOAT(184.30999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-17.600997924804688), UNDEF(0x0), FLOAT(40.21699523925781), UNDEF(0x0), FLOAT(383.2279052734375), UNDEF(0x0), FLOAT(159.42498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-18.042999267578125), UNDEF(0x0), FLOAT(40.266998291015625), UNDEF(0x0), FLOAT(384.0269775390625), UNDEF(0x0), FLOAT(162.406982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-17.412994384765625), UNDEF(0x0), FLOAT(40.28599548339844), UNDEF(0x0), FLOAT(385.0570068359375), UNDEF(0x0), FLOAT(184.71697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-7.917999267578125), UNDEF(0x0), FLOAT(40.412994384765625), UNDEF(0x0), FLOAT(381.64892578125), UNDEF(0x0), FLOAT(151.79095458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-9.891998291015625), UNDEF(0x0), FLOAT(40.464996337890625), UNDEF(0x0), FLOAT(386.4429931640625), UNDEF(0x0), FLOAT(155.0889892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(-11.785999298095703), UNDEF(0x0), FLOAT(40.24699401855469), UNDEF(0x0), FLOAT(382.282958984375), UNDEF(0x0), FLOAT(147.42498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(-15.177997589111328), UNDEF(0x0), FLOAT(40.11299133300781), UNDEF(0x0), FLOAT(381.2369384765625), UNDEF(0x0), FLOAT(161.9849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-17.506996154785156), UNDEF(0x0), FLOAT(40.4739990234375), UNDEF(0x0), FLOAT(388.3629150390625), UNDEF(0x0), FLOAT(171.80999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(-16.968994140625), UNDEF(0x0), FLOAT(40.84599304199219), UNDEF(0x0), FLOAT(394.3179931640625), UNDEF(0x0), FLOAT(175.76397705078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0), FLOAT(-15.194999694824219), UNDEF(0x0), FLOAT(41.444000244140625), UNDEF(0x0), FLOAT(399.3900146484375), UNDEF(0x0), FLOAT(167.75299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0), FLOAT(-14.25899887084961), UNDEF(0x0), FLOAT(40.365997314453125), UNDEF(0x0), FLOAT(387.179931640625), UNDEF(0x0), FLOAT(163.58599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0), FLOAT(-19.53699493408203), UNDEF(0x0), FLOAT(41.30699157714844), UNDEF(0x0), FLOAT(399.18798828125), UNDEF(0x0), FLOAT(172.61700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0), FLOAT(-13.09499740600586), UNDEF(0x0), FLOAT(40.717987060546875), UNDEF(0x0), FLOAT(392.02294921875), UNDEF(0x0), FLOAT(165.927978515625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), "Wow, pretty quick for them. Oh, and Heiyue's", UNDEF(0x0), INT(10), UNDEF(0x0), 'here, too?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_2#B_0>', UNDEF(0x0), 'Yes. Bermotti called everyone he could.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-12.571998596191406), UNDEF(0x0), FLOAT(40.07099914550781), UNDEF(0x0), FLOAT(378.1448974609375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-13.147998809814453), UNDEF(0x0), FLOAT(40.11299133300781), UNDEF(0x0), FLOAT(380.35791015625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-13.122997283935547), UNDEF(0x0), FLOAT(40.06298828125), UNDEF(0x0), FLOAT(378.43994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(178.83599853515625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-13.303997039794922), UNDEF(0x0), FLOAT(40.076995849609375), UNDEF(0x0), FLOAT(379.177001953125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-11.983997344970703), UNDEF(0x0), FLOAT(40.110992431640625), UNDEF(0x0), FLOAT(378.9429931640625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-10.808998107910156), UNDEF(0x0), FLOAT(40.08799743652344), UNDEF(0x0), FLOAT(377.60595703125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-9.7969970703125), UNDEF(0x0), FLOAT(40.09199523925781), UNDEF(0x0), FLOAT(377.305908203125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-9.53499984741211), UNDEF(0x0), FLOAT(40.28399658203125), UNDEF(0x0), FLOAT(380.751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-9.90999984741211), UNDEF(0x0), FLOAT(40.22599792480469), UNDEF(0x0), FLOAT(379.9549560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-10.933998107910156), UNDEF(0x0), FLOAT(40.115997314453125), UNDEF(0x0), FLOAT(378.407958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(213.511962890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-5.77400016784668), UNDEF(0x0), FLOAT(40.360992431640625), UNDEF(0x0), FLOAT(380.3699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-6.888999938964844), UNDEF(0x0), FLOAT(40.17900085449219), UNDEF(0x0), FLOAT(378.4769287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-9.30099868774414), UNDEF(0x0), FLOAT(40.05999755859375), UNDEF(0x0), FLOAT(375.8409423828125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(231.010986328125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-17.156997680664062), UNDEF(0x0), FLOAT(39.998992919921875), UNDEF(0x0), FLOAT(374.6820068359375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-17.93199920654297), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(374.0919189453125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-15.391998291015625), UNDEF(0x0), FLOAT(40.00299072265625), UNDEF(0x0), FLOAT(377.3419189453125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-16.08300018310547), UNDEF(0x0), FLOAT(40.00199890136719), UNDEF(0x0), FLOAT(377.159912109375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-18.472000122070312), UNDEF(0x0), FLOAT(40.00099182128906), UNDEF(0x0), FLOAT(375.2799072265625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(153.7979736328125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(141.41400146484375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.359996795654297), UNDEF(0x0), FLOAT(41.089996337890625), UNDEF(0x0), FLOAT(375.9639892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.05099868774414), UNDEF(0x0), FLOAT(-165.970947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.00899887084961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.743999481201172), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), '<K>Hey! Where did they all go?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11090), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), '<KR>Did that many people really all head inside?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5150), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.459999084472656), UNDEF(0x0), FLOAT(39.70298767089844), UNDEF(0x0), FLOAT(319.677978515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.363998413085938), UNDEF(0x0), FLOAT(39.72499084472656), UNDEF(0x0), FLOAT(320.4349365234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.46099853515625), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(320.0159912109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-9.941997528076172), UNDEF(0x0), FLOAT(39.76300048828125), UNDEF(0x0), FLOAT(321.4049072265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.0469970703125), UNDEF(0x0), FLOAT(39.73500061035156), UNDEF(0x0), FLOAT(321.7379150390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-10.013999938964844), UNDEF(0x0), FLOAT(39.78399658203125), UNDEF(0x0), FLOAT(323.033935546875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.260997772216797), UNDEF(0x0), FLOAT(39.72698974609375), UNDEF(0x0), FLOAT(321.239013671875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-12.98299789428711), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(322.56494140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-14.067996978759766), UNDEF(0x0), FLOAT(39.71699523925781), UNDEF(0x0), FLOAT(320.7109375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(322.6689453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-11.073997497558594), UNDEF(0x0), FLOAT(39.75099182128906), UNDEF(0x0), FLOAT(322.0399169921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-15.861000061035156), UNDEF(0x0), FLOAT(39.727996826171875), UNDEF(0x0), FLOAT(320.2159423828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-18.374000549316406), UNDEF(0x0), FLOAT(39.79499816894531), UNDEF(0x0), FLOAT(321.1619873046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-17.69300079345703), UNDEF(0x0), FLOAT(39.76799011230469), UNDEF(0x0), FLOAT(320.5009765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-15.064998626708984), UNDEF(0x0), FLOAT(39.72599792480469), UNDEF(0x0), FLOAT(320.7958984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-14.862998962402344), UNDEF(0x0), FLOAT(39.74299621582031), UNDEF(0x0), FLOAT(322.5819091796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-15.652999877929688), UNDEF(0x0), FLOAT(39.74800109863281), UNDEF(0x0), FLOAT(321.888916015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-17.258995056152344), UNDEF(0x0), FLOAT(39.77198791503906), UNDEF(0x0), FLOAT(321.4849853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-17.862998962402344), UNDEF(0x0), FLOAT(39.79499816894531), UNDEF(0x0), FLOAT(322.118896484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-20.086997985839844), UNDEF(0x0), FLOAT(39.87199401855469), UNDEF(0x0), FLOAT(322.25390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-17.008995056152344), UNDEF(0x0), FLOAT(39.78399658203125), UNDEF(0x0), FLOAT(322.930908203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-18.18000030517578), UNDEF(0x0), FLOAT(39.82798767089844), UNDEF(0x0), FLOAT(323.386962890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-19.180999755859375), UNDEF(0x0), FLOAT(39.82499694824219), UNDEF(0x0), FLOAT(321.6429443359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-19.196998596191406), UNDEF(0x0), FLOAT(39.85398864746094), UNDEF(0x0), FLOAT(322.85693359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-17.499000549316406), UNDEF(0x0), FLOAT(39.8179931640625), UNDEF(0x0), FLOAT(324.333984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-18.849998474121094), UNDEF(0x0), FLOAT(39.9010009765625), UNDEF(0x0), FLOAT(325.0589599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-19.759994506835938), UNDEF(0x0), FLOAT(39.9169921875), UNDEF(0x0), FLOAT(324.052978515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-16.445999145507812), UNDEF(0x0), FLOAT(39.75), UNDEF(0x0), FLOAT(321.31591796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-16.019996643066406), UNDEF(0x0), FLOAT(39.76499938964844), UNDEF(0x0), FLOAT(323.3079833984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-14.694000244140625), UNDEF(0x0), FLOAT(39.75199890136719), UNDEF(0x0), FLOAT(324.10693359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-13.75899887084961), UNDEF(0x0), FLOAT(39.74598693847656), UNDEF(0x0), FLOAT(324.751953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-15.902999877929688), UNDEF(0x0), FLOAT(39.77299499511719), UNDEF(0x0), FLOAT(324.7899169921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-14.093997955322266), UNDEF(0x0), FLOAT(39.75898742675781), UNDEF(0x0), FLOAT(327.875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-13.919998168945312), UNDEF(0x0), FLOAT(39.753997802734375), UNDEF(0x0), FLOAT(326.364990234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-15.150997161865234), UNDEF(0x0), FLOAT(39.75799560546875), UNDEF(0x0), FLOAT(325.3099365234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-16.011993408203125), UNDEF(0x0), FLOAT(39.795989990234375), UNDEF(0x0), FLOAT(327.679931640625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-15.84000015258789), UNDEF(0x0), FLOAT(39.77699279785156), UNDEF(0x0), FLOAT(326.052001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-14.93899917602539), UNDEF(0x0), FLOAT(39.761993408203125), UNDEF(0x0), FLOAT(326.5889892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-13.13699722290039), UNDEF(0x0), FLOAT(39.75799560546875), UNDEF(0x0), FLOAT(327.2039794921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.459999084472656), UNDEF(0x0), FLOAT(39.644989013671875), UNDEF(0x0), FLOAT(316.9189453125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.363998413085938), UNDEF(0x0), FLOAT(39.66999816894531), UNDEF(0x0), FLOAT(317.0389404296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.46099853515625), UNDEF(0x0), FLOAT(39.67900085449219), UNDEF(0x0), FLOAT(316.5909423828125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-9.941997528076172), UNDEF(0x0), FLOAT(39.707000732421875), UNDEF(0x0), FLOAT(317.8359375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.0469970703125), UNDEF(0x0), FLOAT(39.67698669433594), UNDEF(0x0), FLOAT(318.0869140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-10.013999938964844), UNDEF(0x0), FLOAT(39.727996826171875), UNDEF(0x0), FLOAT(319.1439208984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.204998016357422), UNDEF(0x0), FLOAT(39.610992431640625), UNDEF(0x0), FLOAT(315.6719970703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-12.98299789428711), UNDEF(0x0), FLOAT(39.683990478515625), UNDEF(0x0), FLOAT(318.700927734375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-14.015998840332031), UNDEF(0x0), FLOAT(39.63800048828125), UNDEF(0x0), FLOAT(317.2099609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(318.8609619140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-11.073997497558594), UNDEF(0x0), FLOAT(39.70599365234375), UNDEF(0x0), FLOAT(318.708984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-15.861000061035156), UNDEF(0x0), FLOAT(39.66499328613281), UNDEF(0x0), FLOAT(317.35595703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-18.374000549316406), UNDEF(0x0), FLOAT(39.74699401855469), UNDEF(0x0), FLOAT(318.0689697265625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-17.69300079345703), UNDEF(0x0), FLOAT(39.71598815917969), UNDEF(0x0), FLOAT(317.39599609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-15.064998626708984), UNDEF(0x0), FLOAT(39.65699768066406), UNDEF(0x0), FLOAT(317.60595703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-14.862998962402344), UNDEF(0x0), FLOAT(39.67399597167969), UNDEF(0x0), FLOAT(318.37890625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-15.652999877929688), UNDEF(0x0), FLOAT(39.69200134277344), UNDEF(0x0), FLOAT(318.5279541015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-17.258995056152344), UNDEF(0x0), FLOAT(39.72099304199219), UNDEF(0x0), FLOAT(318.23193359375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-17.862998962402344), UNDEF(0x0), FLOAT(39.748992919921875), UNDEF(0x0), FLOAT(318.972900390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-20.086997985839844), UNDEF(0x0), FLOAT(39.80400085449219), UNDEF(0x0), FLOAT(318.8489990234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-18.849998474121094), UNDEF(0x0), FLOAT(39.80499267578125), UNDEF(0x0), FLOAT(321.0439453125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-18.18000030517578), UNDEF(0x0), FLOAT(39.77398681640625), UNDEF(0x0), FLOAT(320.10791015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-19.180999755859375), UNDEF(0x0), FLOAT(39.77398681640625), UNDEF(0x0), FLOAT(318.447998046875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-19.196998596191406), UNDEF(0x0), FLOAT(39.7919921875), UNDEF(0x0), FLOAT(319.5830078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-17.499000549316406), UNDEF(0x0), FLOAT(39.766998291015625), UNDEF(0x0), FLOAT(320.742919921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-17.008995056152344), UNDEF(0x0), FLOAT(39.73799133300781), UNDEF(0x0), FLOAT(319.5279541015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-19.759994506835938), UNDEF(0x0), FLOAT(39.822998046875), UNDEF(0x0), FLOAT(320.658935546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-16.445999145507812), UNDEF(0x0), FLOAT(39.697998046875), UNDEF(0x0), FLOAT(318.177978515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-16.019996643066406), UNDEF(0x0), FLOAT(39.71199035644531), UNDEF(0x0), FLOAT(319.2569580078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-14.694000244140625), UNDEF(0x0), FLOAT(39.7139892578125), UNDEF(0x0), FLOAT(320.3699951171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-13.75899887084961), UNDEF(0x0), FLOAT(39.71598815917969), UNDEF(0x0), FLOAT(320.6259765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-15.902999877929688), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(320.8179931640625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-14.93899917602539), UNDEF(0x0), FLOAT(39.740997314453125), UNDEF(0x0), FLOAT(322.3499755859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-13.919998168945312), UNDEF(0x0), FLOAT(39.730987548828125), UNDEF(0x0), FLOAT(321.5599365234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-15.150997161865234), UNDEF(0x0), FLOAT(39.73500061035156), UNDEF(0x0), FLOAT(321.3209228515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-16.011993408203125), UNDEF(0x0), FLOAT(39.75898742675781), UNDEF(0x0), FLOAT(322.8079833984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-15.84000015258789), UNDEF(0x0), FLOAT(39.74800109863281), UNDEF(0x0), FLOAT(321.742919921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-14.093997955322266), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(322.7569580078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-13.13699722290039), UNDEF(0x0), FLOAT(39.73399353027344), UNDEF(0x0), FLOAT(322.5189208984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.58599853515625), UNDEF(0x0), FLOAT(43.18998718261719), UNDEF(0x0), FLOAT(304.114990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.114997863769531), UNDEF(0x0), FLOAT(40.10699462890625), UNDEF(0x0), FLOAT(298.93798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.194999694824219), UNDEF(0x0), FLOAT(40.240997314453125), UNDEF(0x0), FLOAT(305.468994140625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.229999542236328), UNDEF(0x0), FLOAT(41.02799987792969), UNDEF(0x0), FLOAT(315.7069091796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.799999237060547), UNDEF(0x0), FLOAT(-16.986000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6459999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4559998512268066), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4407), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousa', UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.419998168945312), UNDEF(0x0), FLOAT(39.44099426269531), UNDEF(0x0), FLOAT(309.14892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.505996704101562), UNDEF(0x0), FLOAT(41.43499755859375), UNDEF(0x0), FLOAT(315.4049072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.863998413085938), UNDEF(0x0), FLOAT(40.22599792480469), UNDEF(0x0), FLOAT(308.407958984375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlcom.ShardSearchEV', UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(118), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_E#M_2#B_0><K>', UNDEF(0x0), 'Whoa! What is all this?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_E#M_2#B_0><KR>', UNDEF(0x0), 'Look! Footprints!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.57799530029297), UNDEF(0x0), FLOAT(40.404998779296875), UNDEF(0x0), FLOAT(301.638916015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.775997161865234), UNDEF(0x0), FLOAT(41.63899230957031), UNDEF(0x0), FLOAT(300.60400390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.636993408203125), UNDEF(0x0), FLOAT(39.85398864746094), UNDEF(0x0), FLOAT(300.3759765625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(119), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_2#M_2#B[3]><K>', UNDEF(0x0), 'This is a search function the latest tactical orbments', UNDEF(0x0), INT(10), UNDEF(0x0), 'can use...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'But looking at where these footprints are headed...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.431999206542969), UNDEF(0x0), FLOAT(40.00498962402344), UNDEF(0x0), FLOAT(301.1119384765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.476997375488281), UNDEF(0x0), FLOAT(41.13099670410156), UNDEF(0x0), FLOAT(300.2979736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.52199935913086), UNDEF(0x0), FLOAT(40.31298828125), UNDEF(0x0), FLOAT(301.6689453125), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_2#M_2#B[7]><KR>', UNDEF(0x0), 'They all split up to different areas?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0><K>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.37399673461914), UNDEF(0x0), FLOAT(41.105987548828125), UNDEF(0x0), FLOAT(317.06298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3999996185302734), UNDEF(0x0), FLOAT(90.13400268554688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8909997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(254.54498291015625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(227.126953125), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "We ain't got much time. Let's split up after 'em.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldLoop', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(119), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'From the look of it, the hundred some-odd people', UNDEF(0x0), INT(10), UNDEF(0x0), 'here went in three different directions.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(256.364990234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Considering that they all seem to be under someone's", UNDEF(0x0), INT(10), UNDEF(0x0), "control, we'd best restrain them somehow.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.972000122070312), UNDEF(0x0), FLOAT(41.09599304199219), UNDEF(0x0), FLOAT(317.419921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8399996757507324), UNDEF(0x0), FLOAT(-77.46600341796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.908999443054199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(118), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(101.208984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(95.35198974609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Understood. No objections.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E[3#80w98[autoE8]]#M_2#B_0>', UNDEF(0x0), 'Same here! But how should we split up?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.48699951171875), UNDEF(0x0), FLOAT(41.20599365234375), UNDEF(0x0), FLOAT(316.7769775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.239997863769531), UNDEF(0x0), FLOAT(38.77398681640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0949997901916504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1#100w0[autoE0]]#M_2#B_0>', UNDEF(0x0), 'Based on the prints, the bulk of the group headed to', UNDEF(0x0), INT(10), UNDEF(0x0), 'the parts of the park open to the public.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.597999572753906), UNDEF(0x0), FLOAT(39.58099365234375), UNDEF(0x0), FLOAT(281.742919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.99899673461914), UNDEF(0x0), FLOAT(40.94898986816406), UNDEF(0x0), FLOAT(289.116943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.757999420166016), UNDEF(0x0), FLOAT(40.60398864746094), UNDEF(0x0), FLOAT(282.3330078125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(80.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlcom.ShardSearchEV', UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(100), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-6.783998489379883), UNDEF(0x0), FLOAT(39.56498718261719), UNDEF(0x0), FLOAT(279.7889404296875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Those're some pretty wide areas, so best if we send", UNDEF(0x0), INT(10), UNDEF(0x0), 'groups used to patrolling—the police or the guild.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.618000030517578), UNDEF(0x0), FLOAT(41.11799621582031), UNDEF(0x0), FLOAT(317.3509521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.840000152587891), UNDEF(0x0), FLOAT(29.253997802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5829997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldEnd', UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.204998016357422), UNDEF(0x0), FLOAT(39.61000061035156), UNDEF(0x0), FLOAT(315.6719970703125), UNDEF(0x0), FLOAT(316.5809326171875), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(167.52899169921875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E[1#200w0[autoE0]]#M_2#B_0>', UNDEF(0x0), "I'm not a fan of you being the one to call the shots", UNDEF(0x0), INT(10), UNDEF(0x0), 'here... But that does make sense.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'We do have some good experience patrolling. We', UNDEF(0x0), INT(10), UNDEF(0x0), 'take turns once a week, after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.763999938964844), UNDEF(0x0), FLOAT(41.31498718261719), UNDEF(0x0), FLOAT(317.407958984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.439998626708984), UNDEF(0x0), FLOAT(-168.78594970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.190999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-18.141998291015625), UNDEF(0x0), FLOAT(39.75599670410156), UNDEF(0x0), FLOAT(318.972900390625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(352.9969482421875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E[1#170w2[autoE2]]#M_2#B_0>', UNDEF(0x0), "A sound plan. You've all got your bulletproof vests", UNDEF(0x0), INT(10), UNDEF(0x0), 'on, correct?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(118), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(118), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30160', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40309), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40309), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30040', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0227', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40310), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30040', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(41052), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.79999542236328), UNDEF(0x0), FLOAT(41.08000183105469), UNDEF(0x0), FLOAT(318.824951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.6399993896484375), UNDEF(0x0), FLOAT(-30.34600067138672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8359999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Yes, sir!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "We've got everything we need to bring them down!", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40452), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E[1#30w0[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(351.3609619140625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.155998229980469), UNDEF(0x0), FLOAT(41.089996337890625), UNDEF(0x0), FLOAT(317.260986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.519998550415039), UNDEF(0x0), FLOAT(-137.70599365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9570000171661377), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-15), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[#70s10[autoE0]]#M_2#B[#70s07]>', UNDEF(0x0), 'Can we leave the wooded area to Heiyue?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40461), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.616996765136719), UNDEF(0x0), FLOAT(40.88800048828125), UNDEF(0x0), FLOAT(317.5458984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.039999008178711), UNDEF(0x0), FLOAT(-170.82598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.741998672485352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "It seems they've brought their 'bodyguards,' after all.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.87399673461914), UNDEF(0x0), FLOAT(41.17999267578125), UNDEF(0x0), FLOAT(321.2259521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.119999885559082), UNDEF(0x0), FLOAT(45.093994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9719996452331543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.837997436523438), UNDEF(0x0), FLOAT(41.17999267578125), UNDEF(0x0), FLOAT(321.18994140625), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(330.5570068359375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(337.1209716796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(334.4669189453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(332.7178955078125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(338.19091796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(330.85498046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(23.169998168945312), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(234.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-15.861000061035156), UNDEF(0x0), FLOAT(39.66499328613281), UNDEF(0x0), FLOAT(317.35595703125), UNDEF(0x0), FLOAT(51.071990966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-15.062999725341797), UNDEF(0x0), FLOAT(39.65699768066406), UNDEF(0x0), FLOAT(317.60400390625), UNDEF(0x0), FLOAT(49.65899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-14.898998260498047), UNDEF(0x0), FLOAT(39.67900085449219), UNDEF(0x0), FLOAT(318.5159912109375), UNDEF(0x0), FLOAT(75.4229736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-15.652999877929688), UNDEF(0x0), FLOAT(39.69200134277344), UNDEF(0x0), FLOAT(318.5279541015625), UNDEF(0x0), FLOAT(55.35499572753906), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-16.572998046875), UNDEF(0x0), FLOAT(39.70599365234375), UNDEF(0x0), FLOAT(318.409912109375), UNDEF(0x0), FLOAT(61.386993408203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-16.019996643066406), UNDEF(0x0), FLOAT(39.71199035644531), UNDEF(0x0), FLOAT(319.2569580078125), UNDEF(0x0), FLOAT(71.09698486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(40461), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#L_7#G[0]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.877998352050781), UNDEF(0x0), FLOAT(41.03399658203125), UNDEF(0x0), FLOAT(318.5399169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(-132.2659912109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.788999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(40462), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11090), UNDEF(0x0), '<#L[17[autoL7]]#G[1]#M_2#B_0>', UNDEF(0x0), 'What the...! When did they...?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5351), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5351), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Huh... I thought I felt something weird.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.14699935913086), UNDEF(0x0), FLOAT(41.19898986816406), UNDEF(0x0), FLOAT(320.52490234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.476997375488281), UNDEF(0x0), FLOAT(41.13299560546875), UNDEF(0x0), FLOAT(319.2359619140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.227996826171875), UNDEF(0x0), FLOAT(41.24198913574219), UNDEF(0x0), FLOAT(320.60400390625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "Heh. I'm sure I have no idea what you're talking", UNDEF(0x0), INT(10), UNDEF(0x0), 'about.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "We're here at the behest of Lady Ashen and Master", UNDEF(0x0), INT(10), UNDEF(0x0), 'Cao. Please leave it to us.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-60), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Will your group be okay without assistance? The final', UNDEF(0x0), INT(10), UNDEF(0x0), "area seems as though it's been sealed for quite some", UNDEF(0x0), INT(10), UNDEF(0x0), 'time.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.049999237060547), UNDEF(0x0), FLOAT(41.207000732421875), UNDEF(0x0), FLOAT(316.8819580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8799998760223389), UNDEF(0x0), FLOAT(117.69400024414062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.428999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.315000057220459), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.699996948242188), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(120.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.204998016357422), UNDEF(0x0), FLOAT(39.61000061035156), UNDEF(0x0), FLOAT(315.6719970703125), UNDEF(0x0), FLOAT(89.77099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(113.85299682617188), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(115.92098999023438), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(117.96697998046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(113.85498046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(121.22698974609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(113.64700317382812), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(102.34100341796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(60), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3#120w2[autoE2]]#M_2#B[0#50w3]>', UNDEF(0x0), "Right. Place where two massacres happened 'round", UNDEF(0x0), INT(10), UNDEF(0x0), 'the time of the revolution—before there was even a', UNDEF(0x0), INT(10), UNDEF(0x0), 'park here.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.470996856689453), UNDEF(0x0), FLOAT(39.64698791503906), UNDEF(0x0), FLOAT(316.8809814453125), UNDEF(0x0), FLOAT(64.03399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.45199966430664), UNDEF(0x0), FLOAT(39.6669921875), UNDEF(0x0), FLOAT(317.031005859375), UNDEF(0x0), FLOAT(113.85299682617188), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(318.8609619140625), UNDEF(0x0), FLOAT(126.37399291992188), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-11.073997497558594), UNDEF(0x0), FLOAT(39.70599365234375), UNDEF(0x0), FLOAT(318.708984375), UNDEF(0x0), FLOAT(120.16000366210938), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0301', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40505', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftArm', UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightArm', UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftForeArm', UNDEF(0x0), FLOAT(-35.0), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), FLOAT(-35.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftElbowRoll', UNDEF(0x0), FLOAT(-17.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightElbowRoll', UNDEF(0x0), FLOAT(-17.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Oh. One of them was when the Imperial Army fired', UNDEF(0x0), INT(10), UNDEF(0x0), "a barrage on the revolutionary forces, wasn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "And the other was during Auguste's reign of terror...", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.354999542236328), UNDEF(0x0), FLOAT(41.05198669433594), UNDEF(0x0), FLOAT(316.9859619140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4799998998641968), UNDEF(0x0), FLOAT(14.733997344970703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7559998035430908), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'The area has been sealed off ever since as a historical', UNDEF(0x0), INT(10), UNDEF(0x0), 'site in order to honor the dead.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-21), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.333000183105469), UNDEF(0x0), FLOAT(41.01499938964844), UNDEF(0x0), FLOAT(316.9840087890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.944000244140625), UNDEF(0x0), FLOAT(40.7659912109375), UNDEF(0x0), FLOAT(316.1448974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.234996795654297), UNDEF(0x0), FLOAT(40.95599365234375), UNDEF(0x0), FLOAT(317.02294921875), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.518997192382812), UNDEF(0x0), FLOAT(39.67698669433594), UNDEF(0x0), FLOAT(316.656982421875), UNDEF(0x0), FLOAT(296.0469970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-9.981998443603516), UNDEF(0x0), FLOAT(39.70799255371094), UNDEF(0x0), FLOAT(317.7550048828125), UNDEF(0x0), FLOAT(222.5159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-11.11199951171875), UNDEF(0x0), FLOAT(40.91400146484375), UNDEF(0x0), FLOAT(316.8900146484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.666999816894531), UNDEF(0x0), FLOAT(40.98500061035156), UNDEF(0x0), FLOAT(317.04296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.862998962402344), UNDEF(0x0), FLOAT(60.91499328613281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.934999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-17.696998596191406), UNDEF(0x0), FLOAT(39.71598815917969), UNDEF(0x0), FLOAT(317.3948974609375), UNDEF(0x0), FLOAT(99.15298461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-18.36199951171875), UNDEF(0x0), FLOAT(39.74699401855469), UNDEF(0x0), FLOAT(318.096923828125), UNDEF(0x0), FLOAT(138.94000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), "It's glowing again... Does it want us to go that way?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaruki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "Hah! Guess we know who's waiting for us over there.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.75299835205078), UNDEF(0x0), FLOAT(41.26499938964844), UNDEF(0x0), FLOAT(317.5989990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.416999816894531), UNDEF(0x0), FLOAT(-65.48397827148438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0301', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftArm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightArm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftForeArm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftElbowRoll', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightElbowRoll', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Huh? What're you talking about?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E[1#100w2[autoE2]]#M_2#B_0>', UNDEF(0x0), "It doesn't matter at the moment. But are you certain", UNDEF(0x0), INT(10), UNDEF(0x0), "you'll be okay with just the handful of you?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.979999542236328), UNDEF(0x0), FLOAT(40.959991455078125), UNDEF(0x0), FLOAT(317.3359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6569995880126953), UNDEF(0x0), FLOAT(79.875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4509992599487305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.963996887207031), UNDEF(0x0), FLOAT(40.95500183105469), UNDEF(0x0), FLOAT(317.2449951171875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYarukiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_8#M_2#B_0><KR>', UNDEF(0x0), 'Right... Even if Elaine and Mr. Zeman are with you,', UNDEF(0x0), INT(10), UNDEF(0x0), "we're dealing with a lot of people here.", UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(284.7379150390625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(263.3319091796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(298.928955078125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(274.6209716796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(243.81396484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(227.322998046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(222.06500244140625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E_0#M_2#B_0><KR>', UNDEF(0x0), "If needed, perhaps some of our 'assistants' could lend", UNDEF(0x0), INT(10), UNDEF(0x0), 'you a hand.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#L[0[autoL0]]#l[0[autol0]]#G[1]#g[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), "Woman's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L[0[autoL0]]#l[0[autol0]]#G[1]#g[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33926), UNDEF(0x0), "There won't be any need for that.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(313.4249267578125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), FLOAT(-9.187000274658203), UNDEF(0x0), FLOAT(39.839996337890625), UNDEF(0x0), FLOAT(323.865966796875), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.61199951171875), UNDEF(0x0), FLOAT(40.68798828125), UNDEF(0x0), FLOAT(330.79296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.20199966430664), UNDEF(0x0), FLOAT(40.6719970703125), UNDEF(0x0), FLOAT(328.6279296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.298999786376953), UNDEF(0x0), FLOAT(40.864990234375), UNDEF(0x0), FLOAT(330.8319091796875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.45199966430664), UNDEF(0x0), FLOAT(39.66400146484375), UNDEF(0x0), FLOAT(317.031005859375), UNDEF(0x0), FLOAT(346.053955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-11.907997131347656), UNDEF(0x0), FLOAT(39.68299865722656), UNDEF(0x0), FLOAT(318.3629150390625), UNDEF(0x0), FLOAT(352.06396484375), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(358.3829345703125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(350.305908203125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(349.1510009765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(359.7509765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(7.805999755859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(318.8609619140625), UNDEF(0x0), FLOAT(11.14999771118164), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-11.073997497558594), UNDEF(0x0), FLOAT(39.70599365234375), UNDEF(0x0), FLOAT(318.708984375), UNDEF(0x0), FLOAT(358.9189453125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5351), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-14.692996978759766), UNDEF(0x0), FLOAT(39.71199035644531), UNDEF(0x0), FLOAT(320.364013671875), UNDEF(0x0), FLOAT(16.54199981689453), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-13.763999938964844), UNDEF(0x0), FLOAT(39.71299743652344), UNDEF(0x0), FLOAT(320.6199951171875), UNDEF(0x0), FLOAT(15.740997314453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-15.902999877929688), UNDEF(0x0), FLOAT(39.73500061035156), UNDEF(0x0), FLOAT(320.8179931640625), UNDEF(0x0), FLOAT(15.542999267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-14.93899917602539), UNDEF(0x0), FLOAT(39.739990234375), UNDEF(0x0), FLOAT(322.3499755859375), UNDEF(0x0), FLOAT(25.60399627685547), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-14.14699935913086), UNDEF(0x0), FLOAT(39.730987548828125), UNDEF(0x0), FLOAT(321.595947265625), UNDEF(0x0), FLOAT(16.90399932861328), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-15.150997161865234), UNDEF(0x0), FLOAT(39.733001708984375), UNDEF(0x0), FLOAT(321.3209228515625), UNDEF(0x0), FLOAT(16.90399932861328), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-16.011993408203125), UNDEF(0x0), FLOAT(39.75799560546875), UNDEF(0x0), FLOAT(322.8079833984375), UNDEF(0x0), FLOAT(16.90399932861328), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-15.84000015258789), UNDEF(0x0), FLOAT(39.74598693847656), UNDEF(0x0), FLOAT(321.742919921875), UNDEF(0x0), FLOAT(16.90399932861328), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-14.093997955322266), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(322.7569580078125), UNDEF(0x0), FLOAT(4.489999771118164), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-13.13699722290039), UNDEF(0x0), FLOAT(39.733001708984375), UNDEF(0x0), FLOAT(322.5189208984375), UNDEF(0x0), FLOAT(16.90399932861328), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-18.36199951171875), UNDEF(0x0), FLOAT(39.74699401855469), UNDEF(0x0), FLOAT(318.096923828125), UNDEF(0x0), FLOAT(39.47999572753906), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-17.696998596191406), UNDEF(0x0), FLOAT(39.71598815917969), UNDEF(0x0), FLOAT(317.3948974609375), UNDEF(0x0), FLOAT(17.287994384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-17.258995056152344), UNDEF(0x0), FLOAT(39.72099304199219), UNDEF(0x0), FLOAT(318.23193359375), UNDEF(0x0), FLOAT(30.249000549316406), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-18.141998291015625), UNDEF(0x0), FLOAT(39.75599670410156), UNDEF(0x0), FLOAT(318.972900390625), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-20.086997985839844), UNDEF(0x0), FLOAT(39.80400085449219), UNDEF(0x0), FLOAT(318.8489990234375), UNDEF(0x0), FLOAT(60.23799133300781), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-18.849998474121094), UNDEF(0x0), FLOAT(39.80499267578125), UNDEF(0x0), FLOAT(321.0439453125), UNDEF(0x0), FLOAT(76.927001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-18.18000030517578), UNDEF(0x0), FLOAT(39.77398681640625), UNDEF(0x0), FLOAT(320.10791015625), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-19.180999755859375), UNDEF(0x0), FLOAT(39.77398681640625), UNDEF(0x0), FLOAT(318.447998046875), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-19.196998596191406), UNDEF(0x0), FLOAT(39.7919921875), UNDEF(0x0), FLOAT(319.5830078125), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-17.499000549316406), UNDEF(0x0), FLOAT(39.766998291015625), UNDEF(0x0), FLOAT(320.742919921875), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-17.008995056152344), UNDEF(0x0), FLOAT(39.73799133300781), UNDEF(0x0), FLOAT(319.5279541015625), UNDEF(0x0), FLOAT(23.89899444580078), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-19.759994506835938), UNDEF(0x0), FLOAT(39.822998046875), UNDEF(0x0), FLOAT(320.658935546875), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41349), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.599998474121094), UNDEF(0x0), FLOAT(41.03099060058594), UNDEF(0x0), FLOAT(318.3739013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.776998519897461), UNDEF(0x0), FLOAT(146.7149658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9239997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33927), UNDEF(0x0), 'Rixia!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33928), UNDEF(0x0), 'And Renne, too?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.04999542236328), UNDEF(0x0), FLOAT(41.06199645996094), UNDEF(0x0), FLOAT(319.365966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.576999664306641), UNDEF(0x0), FLOAT(-131.88397216796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9659996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33929), UNDEF(0x0), "Huh? Isn't that the dancer from Crossbell we met at", UNDEF(0x0), INT(10), UNDEF(0x0), 'that party...?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33930), UNDEF(0x0), "Oh! I thought she'd already left the capital with Lady", UNDEF(0x0), INT(10), UNDEF(0x0), 'Ashen.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.812999725341797), UNDEF(0x0), FLOAT(39.6510009765625), UNDEF(0x0), FLOAT(317.31591796875), UNDEF(0x0), FLOAT(10.229000091552734), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.817996978759766), UNDEF(0x0), FLOAT(39.70799255371094), UNDEF(0x0), FLOAT(319.6549072265625), UNDEF(0x0), FLOAT(18.84099578857422), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(39.6510009765625), UNDEF(0x0), FLOAT(316.501953125), UNDEF(0x0), FLOAT(13.166000366210938), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-10.083000183105469), UNDEF(0x0), FLOAT(39.72599792480469), UNDEF(0x0), FLOAT(319.2269287109375), UNDEF(0x0), FLOAT(336.430908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.518997192382812), UNDEF(0x0), FLOAT(39.67698669433594), UNDEF(0x0), FLOAT(316.656982421875), UNDEF(0x0), FLOAT(347.06689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.463996887207031), UNDEF(0x0), FLOAT(39.65599060058594), UNDEF(0x0), FLOAT(316.470947265625), UNDEF(0x0), FLOAT(5.554998397827148), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-10.352996826171875), UNDEF(0x0), FLOAT(39.774993896484375), UNDEF(0x0), FLOAT(322.9869384765625), UNDEF(0x0), FLOAT(209.15899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-10.435997009277344), UNDEF(0x0), FLOAT(39.78498840332031), UNDEF(0x0), FLOAT(323.7689208984375), UNDEF(0x0), FLOAT(214.56097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-14.195999145507812), UNDEF(0x0), FLOAT(39.67399597167969), UNDEF(0x0), FLOAT(318.7908935546875), UNDEF(0x0), FLOAT(51.071990966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-15.338996887207031), UNDEF(0x0), FLOAT(39.72599792480469), UNDEF(0x0), FLOAT(320.5369873046875), UNDEF(0x0), FLOAT(74.18399047851562), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-14.562000274658203), UNDEF(0x0), FLOAT(39.71099853515625), UNDEF(0x0), FLOAT(320.242919921875), UNDEF(0x0), FLOAT(69.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-14.541999816894531), UNDEF(0x0), FLOAT(39.66099548339844), UNDEF(0x0), FLOAT(318.0439453125), UNDEF(0x0), FLOAT(49.65899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-14.427997589111328), UNDEF(0x0), FLOAT(39.694000244140625), UNDEF(0x0), FLOAT(319.4599609375), UNDEF(0x0), FLOAT(58.46099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-15.180999755859375), UNDEF(0x0), FLOAT(39.67999267578125), UNDEF(0x0), FLOAT(318.4329833984375), UNDEF(0x0), FLOAT(55.35499572753906), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-17.319000244140625), UNDEF(0x0), FLOAT(39.72898864746094), UNDEF(0x0), FLOAT(318.5570068359375), UNDEF(0x0), FLOAT(59.58099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-18.141998291015625), UNDEF(0x0), FLOAT(39.75599670410156), UNDEF(0x0), FLOAT(318.972900390625), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-19.922996520996094), UNDEF(0x0), FLOAT(39.80400085449219), UNDEF(0x0), FLOAT(319.093994140625), UNDEF(0x0), FLOAT(70.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-18.644996643066406), UNDEF(0x0), FLOAT(39.800994873046875), UNDEF(0x0), FLOAT(321.0919189453125), UNDEF(0x0), FLOAT(76.927001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-17.656997680664062), UNDEF(0x0), FLOAT(39.75898742675781), UNDEF(0x0), FLOAT(319.9678955078125), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-19.180999755859375), UNDEF(0x0), FLOAT(39.77398681640625), UNDEF(0x0), FLOAT(318.447998046875), UNDEF(0x0), FLOAT(91.1669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-18.932998657226562), UNDEF(0x0), FLOAT(39.79100036621094), UNDEF(0x0), FLOAT(319.98193359375), UNDEF(0x0), FLOAT(76.26199340820312), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-17.3489990234375), UNDEF(0x0), FLOAT(39.761993408203125), UNDEF(0x0), FLOAT(320.6319580078125), UNDEF(0x0), FLOAT(63.01499938964844), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-16.670997619628906), UNDEF(0x0), FLOAT(39.72898864746094), UNDEF(0x0), FLOAT(319.458984375), UNDEF(0x0), FLOAT(61.5), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-19.759994506835938), UNDEF(0x0), FLOAT(39.822998046875), UNDEF(0x0), FLOAT(320.658935546875), UNDEF(0x0), FLOAT(58.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-16.100997924804688), UNDEF(0x0), FLOAT(39.694000244140625), UNDEF(0x0), FLOAT(318.31494140625), UNDEF(0x0), FLOAT(61.386993408203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-15.54800033569336), UNDEF(0x0), FLOAT(39.70399475097656), UNDEF(0x0), FLOAT(319.1619873046875), UNDEF(0x0), FLOAT(71.09698486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-14.905998229980469), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(321.7999267578125), UNDEF(0x0), FLOAT(75.23397827148438), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-14.351997375488281), UNDEF(0x0), FLOAT(39.73199462890625), UNDEF(0x0), FLOAT(321.4580078125), UNDEF(0x0), FLOAT(74.4329833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-16.458999633789062), UNDEF(0x0), FLOAT(39.75498962402344), UNDEF(0x0), FLOAT(321.7869873046875), UNDEF(0x0), FLOAT(71.9019775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-15.477996826171875), UNDEF(0x0), FLOAT(39.75498962402344), UNDEF(0x0), FLOAT(323.2669677734375), UNDEF(0x0), FLOAT(81.96298217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(39.739990234375), UNDEF(0x0), FLOAT(322.512939453125), UNDEF(0x0), FLOAT(73.26300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-15.627998352050781), UNDEF(0x0), FLOAT(39.74699401855469), UNDEF(0x0), FLOAT(322.032958984375), UNDEF(0x0), FLOAT(73.26300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-16.550994873046875), UNDEF(0x0), FLOAT(39.77899169921875), UNDEF(0x0), FLOAT(323.7249755859375), UNDEF(0x0), FLOAT(73.26300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-16.378997802734375), UNDEF(0x0), FLOAT(39.76399230957031), UNDEF(0x0), FLOAT(322.659912109375), UNDEF(0x0), FLOAT(73.26300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-14.868999481201172), UNDEF(0x0), FLOAT(39.753997802734375), UNDEF(0x0), FLOAT(323.9599609375), UNDEF(0x0), FLOAT(91.677978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-14.187000274658203), UNDEF(0x0), FLOAT(39.739990234375), UNDEF(0x0), FLOAT(323.199951171875), UNDEF(0x0), FLOAT(73.26300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-14.659000396728516), UNDEF(0x0), FLOAT(39.66899108886719), UNDEF(0x0), FLOAT(318.284912109375), UNDEF(0x0), FLOAT(49.65899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-15.312999725341797), UNDEF(0x0), FLOAT(39.68699645996094), UNDEF(0x0), FLOAT(318.5880126953125), UNDEF(0x0), FLOAT(55.35499572753906), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-16.232994079589844), UNDEF(0x0), FLOAT(39.69898986816406), UNDEF(0x0), FLOAT(318.469970703125), UNDEF(0x0), FLOAT(61.386993408203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-15.680000305175781), UNDEF(0x0), FLOAT(39.70799255371094), UNDEF(0x0), FLOAT(319.31689453125), UNDEF(0x0), FLOAT(71.09698486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0), FLOAT(-9.187000274658203), UNDEF(0x0), FLOAT(39.839996337890625), UNDEF(0x0), FLOAT(323.865966796875), UNDEF(0x0), FLOAT(163.24798583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-11.057998657226562), UNDEF(0x0), FLOAT(39.74598693847656), UNDEF(0x0), FLOAT(321.7239990234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-11.441997528076172), UNDEF(0x0), FLOAT(39.74699401855469), UNDEF(0x0), FLOAT(322.408935546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.147998809814453), UNDEF(0x0), FLOAT(40.98199462890625), UNDEF(0x0), FLOAT(321.7569580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.196998596191406), UNDEF(0x0), FLOAT(40.865997314453125), UNDEF(0x0), FLOAT(320.761962890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.064998626708984), UNDEF(0x0), FLOAT(41.0989990234375), UNDEF(0x0), FLOAT(321.6610107421875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2423), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33931), UNDEF(0x0), 'I got a call from Bermotti, so I came to join in on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the fun.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[4]#e[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33932), UNDEF(0x0), "If Arkride Solutions needs a hand, I'm more than", UNDEF(0x0), INT(10), UNDEF(0x0), 'willing to lend mine.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.989997863769531), UNDEF(0x0), FLOAT(40.99699401855469), UNDEF(0x0), FLOAT(319.636962890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8359999656677246), UNDEF(0x0), FLOAT(162.822998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.187999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33933), UNDEF(0x0), 'We sure do! Thank you so much!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33934), UNDEF(0x0), 'Having you along is worth another hundred people.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.34499740600586), UNDEF(0x0), FLOAT(41.14399719238281), UNDEF(0x0), FLOAT(322.4359130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.156000137329102), UNDEF(0x0), FLOAT(83.54299926757812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9900000095367432), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33935), UNDEF(0x0), 'Ashen asked me to stay behind and take care of any', UNDEF(0x0), INT(10), UNDEF(0x0), "unfinished business here in Edith, so I'm here to", UNDEF(0x0), INT(10), UNDEF(0x0), 'help, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(40451), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33936), UNDEF(0x0), 'I will be assisting you, members of the Lu and Lee', UNDEF(0x0), INT(10), UNDEF(0x0), 'families.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.275997161865234), UNDEF(0x0), FLOAT(41.08399963378906), UNDEF(0x0), FLOAT(321.5050048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.36399996280670166), UNDEF(0x0), FLOAT(-113.49697875976562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.928999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E[33333332[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33937), UNDEF(0x0), 'It is an honor... But, are you certain?', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukase', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33938), UNDEF(0x0), "Considering their numbers, wouldn't it be better for", UNDEF(0x0), INT(10), UNDEF(0x0), "you to join the fixer's group?", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.345996856689453), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(322.43798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8439998626708984), UNDEF(0x0), FLOAT(105.14297485351562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8420000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33939), UNDEF(0x0), "No. Given the situation, I think we'll need to prepare", UNDEF(0x0), INT(10), UNDEF(0x0), 'for more than just the one threat.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33940), UNDEF(0x0), 'Members of the police and guild, please be careful.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.031997680664062), UNDEF(0x0), FLOAT(41.2139892578125), UNDEF(0x0), FLOAT(319.4169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.282999038696289), UNDEF(0x0), FLOAT(156.86297607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0229997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukaseEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33941), UNDEF(0x0), "Understood. We've called for backup, and they'll be", UNDEF(0x0), INT(10), UNDEF(0x0), 'deployed to all areas as soon as they arrive.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33942), UNDEF(0x0), 'Arkride, you guys be careful!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.819999694824219), UNDEF(0x0), FLOAT(41.20599365234375), UNDEF(0x0), FLOAT(317.4449462890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.203998565673828), UNDEF(0x0), FLOAT(-114.8179931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0639996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33943), UNDEF(0x0), "Yeah, you all, too. Right, then. Let's get movin'!", UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[#70s32[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40311), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(326.2569580078125), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.9739990234375), UNDEF(0x0), FLOAT(40.886993408203125), UNDEF(0x0), FLOAT(317.637939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.555999755859375), UNDEF(0x0), FLOAT(-53.45799255371094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.23799991607666), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.902000427246094), UNDEF(0x0), FLOAT(40.886993408203125), UNDEF(0x0), FLOAT(317.7359619140625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33944), UNDEF(0x0), 'From here, the police, guild, Heiyue, and Arkride', UNDEF(0x0), INT(10), UNDEF(0x0), 'Solutions will begin their joint mission.', UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(14.324996948242188), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(231.16400146484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(277.0819091796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(261.1219482421875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(259.5679931640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(244.9749755859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(284.947998046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(228.91796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(135.510986328125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(154.053955078125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(134.09796142578125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(142.89996337890625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(139.79400634765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(120.88299560546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(140.24200439453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(165.364990234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(164.56298828125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(162.031982421875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(172.09295654296875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(175.594970703125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(163.39300537109375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(163.39300537109375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(163.39300537109375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(181.8079833984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(175.26995849609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.000999450683594), UNDEF(0x0), FLOAT(41.10198974609375), UNDEF(0x0), FLOAT(317.2919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.403999328613281), UNDEF(0x0), FLOAT(176.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9829998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1059999465942383), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.812999725341797), UNDEF(0x0), FLOAT(39.64898681640625), UNDEF(0x0), FLOAT(317.31591796875), UNDEF(0x0), FLOAT(307.1319580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-15.338996887207031), UNDEF(0x0), FLOAT(39.72599792480469), UNDEF(0x0), FLOAT(320.5369873046875), UNDEF(0x0), FLOAT(154.553955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(318.8609619140625), UNDEF(0x0), FLOAT(235.81298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-10.750999450683594), UNDEF(0x0), FLOAT(39.70500183105469), UNDEF(0x0), FLOAT(318.3330078125), UNDEF(0x0), FLOAT(259.260986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-17.319000244140625), UNDEF(0x0), FLOAT(39.72898864746094), UNDEF(0x0), FLOAT(318.5570068359375), UNDEF(0x0), FLOAT(113.1929931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-18.141998291015625), UNDEF(0x0), FLOAT(39.75599670410156), UNDEF(0x0), FLOAT(318.972900390625), UNDEF(0x0), FLOAT(112.23199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-19.922996520996094), UNDEF(0x0), FLOAT(39.80400085449219), UNDEF(0x0), FLOAT(319.093994140625), UNDEF(0x0), FLOAT(105.32498168945312), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-18.644996643066406), UNDEF(0x0), FLOAT(39.800994873046875), UNDEF(0x0), FLOAT(321.0919189453125), UNDEF(0x0), FLOAT(130.53900146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-17.656997680664062), UNDEF(0x0), FLOAT(39.75898742675781), UNDEF(0x0), FLOAT(319.9678955078125), UNDEF(0x0), FLOAT(112.23199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-19.180999755859375), UNDEF(0x0), FLOAT(39.77398681640625), UNDEF(0x0), FLOAT(318.447998046875), UNDEF(0x0), FLOAT(95.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-18.932998657226562), UNDEF(0x0), FLOAT(39.79100036621094), UNDEF(0x0), FLOAT(319.98193359375), UNDEF(0x0), FLOAT(129.87396240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-17.3489990234375), UNDEF(0x0), FLOAT(39.761993408203125), UNDEF(0x0), FLOAT(320.6319580078125), UNDEF(0x0), FLOAT(116.62698364257812), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-16.670997619628906), UNDEF(0x0), FLOAT(39.72898864746094), UNDEF(0x0), FLOAT(319.458984375), UNDEF(0x0), FLOAT(115.11199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-19.759994506835938), UNDEF(0x0), FLOAT(39.822998046875), UNDEF(0x0), FLOAT(320.658935546875), UNDEF(0x0), FLOAT(112.23199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(119), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L[1#200w0[autoL0]]#G[1#200w3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33945), UNDEF(0x0), 'Everyone, share your comm codes. If anything comes', UNDEF(0x0), INT(10), UNDEF(0x0), 'up, contact the others immediately!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Everyone', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(34301), UNDEF(0x0), '<S6>Right!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.519996643066406), UNDEF(0x0), FLOAT(40.834991455078125), UNDEF(0x0), FLOAT(318.118896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.891998291015625), UNDEF(0x0), FLOAT(40.12199401855469), UNDEF(0x0), FLOAT(318.6959228515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.04199981689453), UNDEF(0x0), FLOAT(40.4119873046875), UNDEF(0x0), FLOAT(316.053955078125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'EV_02C_16_00_PEOPLE_RUN', UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.906997680664062), UNDEF(0x0), FLOAT(40.9739990234375), UNDEF(0x0), FLOAT(320.9779052734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4130001068115234), UNDEF(0x0), FLOAT(31.784996032714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4509992599487305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(333.5989990234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33946), UNDEF(0x0), "I know I don't have to worry about you, Rixia, but", UNDEF(0x0), INT(10), UNDEF(0x0), 'still, be careful. You got that?', UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.298999786376953), UNDEF(0x0), FLOAT(41.108001708984375), UNDEF(0x0), FLOAT(322.4239501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.719999313354492), UNDEF(0x0), FLOAT(77.31500244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3249998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E[33333332[autoE2]]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33947), UNDEF(0x0), 'Yes, you, too! Please, go and put a stop to whatever', UNDEF(0x0), INT(10), UNDEF(0x0), "he's up to!", UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E[#70s32[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E[#60s3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-31.660995483398438), UNDEF(0x0), FLOAT(40.21299743652344), UNDEF(0x0), FLOAT(307.972900390625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41045), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-15.312000274658203), UNDEF(0x0), FLOAT(39.70899963378906), UNDEF(0x0), FLOAT(319.6639404296875), UNDEF(0x0), FLOAT(233.83197021484375), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), 'chr5113', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEQU0329Megane', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.207000732421875), UNDEF(0x0), FLOAT(40.26399230957031), UNDEF(0x0), FLOAT(318.0419921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.238998413085938), UNDEF(0x0), FLOAT(40.0260009765625), UNDEF(0x0), FLOAT(315.5489501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.940994262695312), UNDEF(0x0), FLOAT(40.90599060058594), UNDEF(0x0), FLOAT(317.222900390625), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(274.762939453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-34.233001708984375), UNDEF(0x0), FLOAT(40.28199768066406), UNDEF(0x0), FLOAT(305.825927734375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-13.58199691772461), UNDEF(0x0), FLOAT(39.365997314453125), UNDEF(0x0), FLOAT(293.5299072265625), UNDEF(0x0), FLOAT(173.98095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-18.188995361328125), UNDEF(0x0), FLOAT(39.53099060058594), UNDEF(0x0), FLOAT(303.43896484375), UNDEF(0x0), FLOAT(166.11895751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-17.165000915527344), UNDEF(0x0), FLOAT(39.51499938964844), UNDEF(0x0), FLOAT(303.5570068359375), UNDEF(0x0), FLOAT(166.20794677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-12.458000183105469), UNDEF(0x0), FLOAT(39.34098815917969), UNDEF(0x0), FLOAT(289.0999755859375), UNDEF(0x0), FLOAT(164.51397705078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-13.865997314453125), UNDEF(0x0), FLOAT(39.35699462890625), UNDEF(0x0), FLOAT(292.3900146484375), UNDEF(0x0), FLOAT(163.8089599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-13.616996765136719), UNDEF(0x0), FLOAT(39.339996337890625), UNDEF(0x0), FLOAT(289.635009765625), UNDEF(0x0), FLOAT(164.1669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-14.944999694824219), UNDEF(0x0), FLOAT(39.391998291015625), UNDEF(0x0), FLOAT(294.6429443359375), UNDEF(0x0), FLOAT(164.82000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-15.176998138427734), UNDEF(0x0), FLOAT(39.41600036621094), UNDEF(0x0), FLOAT(296.1539306640625), UNDEF(0x0), FLOAT(164.99395751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-17.1719970703125), UNDEF(0x0), FLOAT(39.464996337890625), UNDEF(0x0), FLOAT(296.284912109375), UNDEF(0x0), FLOAT(164.65899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-17.584999084472656), UNDEF(0x0), FLOAT(39.51300048828125), UNDEF(0x0), FLOAT(301.8289794921875), UNDEF(0x0), FLOAT(163.37799072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-16.11699676513672), UNDEF(0x0), FLOAT(39.464996337890625), UNDEF(0x0), FLOAT(298.4359130859375), UNDEF(0x0), FLOAT(163.928955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-16.495994567871094), UNDEF(0x0), FLOAT(39.477996826171875), UNDEF(0x0), FLOAT(297.1009521484375), UNDEF(0x0), FLOAT(165.281005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-17.208999633789062), UNDEF(0x0), FLOAT(39.50299072265625), UNDEF(0x0), FLOAT(299.1749267578125), UNDEF(0x0), FLOAT(163.93096923828125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-16.249000549316406), UNDEF(0x0), FLOAT(39.47898864746094), UNDEF(0x0), FLOAT(300.6649169921875), UNDEF(0x0), FLOAT(163.42596435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-14.854999542236328), UNDEF(0x0), FLOAT(39.42999267578125), UNDEF(0x0), FLOAT(297.6209716796875), UNDEF(0x0), FLOAT(163.7469482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-18.441993713378906), UNDEF(0x0), FLOAT(39.529998779296875), UNDEF(0x0), FLOAT(300.19091796875), UNDEF(0x0), FLOAT(163.60498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-14.220996856689453), UNDEF(0x0), FLOAT(39.345001220703125), UNDEF(0x0), FLOAT(290.159912109375), UNDEF(0x0), FLOAT(164.2049560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-14.625), UNDEF(0x0), FLOAT(39.358001708984375), UNDEF(0x0), FLOAT(291.8779296875), UNDEF(0x0), FLOAT(163.99896240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-5.977998733520508), UNDEF(0x0), FLOAT(39.87599182128906), UNDEF(0x0), FLOAT(266.0849609375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(-11.71500015258789), UNDEF(0x0), FLOAT(39.506988525390625), UNDEF(0x0), FLOAT(279.4320068359375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-9.560997009277344), UNDEF(0x0), FLOAT(39.498992919921875), UNDEF(0x0), FLOAT(276.1119384765625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-4.854000091552734), UNDEF(0x0), FLOAT(39.894989013671875), UNDEF(0x0), FLOAT(261.6549072265625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), FLOAT(-6.261999130249023), UNDEF(0x0), FLOAT(39.92799377441406), UNDEF(0x0), FLOAT(264.9449462890625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), FLOAT(-6.012998580932617), UNDEF(0x0), FLOAT(39.904998779296875), UNDEF(0x0), FLOAT(262.18896484375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-7.340999603271484), UNDEF(0x0), FLOAT(39.875), UNDEF(0x0), FLOAT(267.197998046875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-7.572999954223633), UNDEF(0x0), FLOAT(39.81298828125), UNDEF(0x0), FLOAT(268.708984375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-9.567996978759766), UNDEF(0x0), FLOAT(39.89399719238281), UNDEF(0x0), FLOAT(268.8389892578125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-9.980998992919922), UNDEF(0x0), FLOAT(39.58099365234375), UNDEF(0x0), FLOAT(274.3839111328125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-8.512996673583984), UNDEF(0x0), FLOAT(39.739990234375), UNDEF(0x0), FLOAT(270.989990234375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-8.891998291015625), UNDEF(0x0), FLOAT(39.819000244140625), UNDEF(0x0), FLOAT(269.656005859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-9.604999542236328), UNDEF(0x0), FLOAT(39.73399353027344), UNDEF(0x0), FLOAT(271.72900390625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(-8.645000457763672), UNDEF(0x0), FLOAT(39.62998962402344), UNDEF(0x0), FLOAT(273.219970703125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(-7.250999450683594), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0), FLOAT(270.1759033203125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(-10.837997436523438), UNDEF(0x0), FLOAT(39.69499206542969), UNDEF(0x0), FLOAT(272.7459716796875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(-6.616998672485352), UNDEF(0x0), FLOAT(39.944000244140625), UNDEF(0x0), FLOAT(262.7139892578125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(-7.020999908447266), UNDEF(0x0), FLOAT(39.94898986816406), UNDEF(0x0), FLOAT(264.4320068359375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5351), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(11090), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.07799530029297), UNDEF(0x0), FLOAT(40.345001220703125), UNDEF(0x0), FLOAT(301.180908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-32.63099670410156), UNDEF(0x0), FLOAT(41.24800109863281), UNDEF(0x0), FLOAT(308.56494140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.336997985839844), UNDEF(0x0), FLOAT(40.326995849609375), UNDEF(0x0), FLOAT(300.6239013671875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.812999725341797), UNDEF(0x0), FLOAT(39.64698791503906), UNDEF(0x0), FLOAT(317.31591796875), UNDEF(0x0), FLOAT(142.4239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-11.817996978759766), UNDEF(0x0), FLOAT(39.70899963378906), UNDEF(0x0), FLOAT(319.6549072265625), UNDEF(0x0), FLOAT(142.89495849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.518997192382812), UNDEF(0x0), FLOAT(39.675994873046875), UNDEF(0x0), FLOAT(316.656982421875), UNDEF(0x0), FLOAT(146.00799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-9.73699951171875), UNDEF(0x0), FLOAT(39.70599365234375), UNDEF(0x0), FLOAT(317.700927734375), UNDEF(0x0), FLOAT(143.9739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-11.907997131347656), UNDEF(0x0), FLOAT(39.683990478515625), UNDEF(0x0), FLOAT(318.3629150390625), UNDEF(0x0), FLOAT(185.99395751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-10.083000183105469), UNDEF(0x0), FLOAT(39.727996826171875), UNDEF(0x0), FLOAT(319.2269287109375), UNDEF(0x0), FLOAT(168.60400390625), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.463996887207031), UNDEF(0x0), FLOAT(39.65899658203125), UNDEF(0x0), FLOAT(316.470947265625), UNDEF(0x0), FLOAT(140.58294677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-13.048999786376953), UNDEF(0x0), FLOAT(39.68299865722656), UNDEF(0x0), FLOAT(318.8109130859375), UNDEF(0x0), FLOAT(141.58099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.96500015258789), UNDEF(0x0), FLOAT(39.63800048828125), UNDEF(0x0), FLOAT(317.2689208984375), UNDEF(0x0), FLOAT(141.3399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-11.051998138427734), UNDEF(0x0), FLOAT(39.74598693847656), UNDEF(0x0), FLOAT(321.7269287109375), UNDEF(0x0), FLOAT(135.59100341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(318.8609619140625), UNDEF(0x0), FLOAT(162.23895263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-10.79800033569336), UNDEF(0x0), FLOAT(39.70500183105469), UNDEF(0x0), FLOAT(318.4039306640625), UNDEF(0x0), FLOAT(168.05999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(118), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), FLOAT(213.60198974609375), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(118), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(274.6400146484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#L_7#G[7]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33948), UNDEF(0x0), 'Wuh... What?!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(119), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(33949), UNDEF(0x0), 'Come on! Forget about that and get moving!', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.071998596191406), UNDEF(0x0), FLOAT(40.53399658203125), UNDEF(0x0), FLOAT(314.5489501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.819999694824219), UNDEF(0x0), FLOAT(-35.12599182128906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.494998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.96099853515625), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(52.73699951171875), UNDEF(0x0), FLOAT(41.43998718261719), UNDEF(0x0), FLOAT(281.5709228515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-7.602998733520508), UNDEF(0x0), FLOAT(39.67999267578125), UNDEF(0x0), FLOAT(314.52099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(22.207000732421875), UNDEF(0x0), FLOAT(40.00599670410156), UNDEF(0x0), FLOAT(304.001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.01499999687075615), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-7.331998825073242), UNDEF(0x0), FLOAT(39.70399475097656), UNDEF(0x0), FLOAT(315.5439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(22.477996826171875), UNDEF(0x0), FLOAT(39.98899841308594), UNDEF(0x0), FLOAT(305.02490234375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-8.356998443603516), UNDEF(0x0), FLOAT(39.65998840332031), UNDEF(0x0), FLOAT(313.9949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(21.45299530029297), UNDEF(0x0), FLOAT(40.045989990234375), UNDEF(0x0), FLOAT(303.4759521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-9.419998168945312), UNDEF(0x0), FLOAT(39.644989013671875), UNDEF(0x0), FLOAT(314.1448974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(20.4949951171875), UNDEF(0x0), FLOAT(40.00299072265625), UNDEF(0x0), FLOAT(304.180908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-8.060997009277344), UNDEF(0x0), FLOAT(39.70298767089844), UNDEF(0x0), FLOAT(316.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(21.85399627685547), UNDEF(0x0), FLOAT(39.99800109863281), UNDEF(0x0), FLOAT(306.0369873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-8.951000213623047), UNDEF(0x0), FLOAT(39.670989990234375), UNDEF(0x0), FLOAT(315.1949462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(20.96399688720703), UNDEF(0x0), FLOAT(39.97599792480469), UNDEF(0x0), FLOAT(305.22998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-10.10799789428711), UNDEF(0x0), FLOAT(39.66899108886719), UNDEF(0x0), FLOAT(315.7689208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(19.545997619628906), UNDEF(0x0), FLOAT(39.95899963378906), UNDEF(0x0), FLOAT(305.5880126953125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-10.979000091552734), UNDEF(0x0), FLOAT(39.66999816894531), UNDEF(0x0), FLOAT(316.701904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(18.087997436523438), UNDEF(0x0), FLOAT(39.95298767089844), UNDEF(0x0), FLOAT(305.14599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-9.28499984741211), UNDEF(0x0), FLOAT(39.69999694824219), UNDEF(0x0), FLOAT(316.64794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(20.368995666503906), UNDEF(0x0), FLOAT(39.993988037109375), UNDEF(0x0), FLOAT(306.4678955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvXerosFootSE_LOOP', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-9.83599853515625), UNDEF(0x0), FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(316.35791015625), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(19.819000244140625), UNDEF(0x0), FLOAT(41.0159912109375), UNDEF(0x0), FLOAT(306.177978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(41087), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-10.765998840332031), UNDEF(0x0), FLOAT(39.64599609375), UNDEF(0x0), FLOAT(315.2689208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(19.33899688720703), UNDEF(0x0), FLOAT(39.968994140625), UNDEF(0x0), FLOAT(304.6669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-10.285999298095703), UNDEF(0x0), FLOAT(39.70098876953125), UNDEF(0x0), FLOAT(317.782958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(18.61199951171875), UNDEF(0x0), FLOAT(39.96299743652344), UNDEF(0x0), FLOAT(306.2899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.476999282836914), UNDEF(0x0), FLOAT(40.86000061035156), UNDEF(0x0), FLOAT(314.012939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.071998596191406), UNDEF(0x0), FLOAT(41.41499328613281), UNDEF(0x0), FLOAT(317.4739990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.192999839782715), UNDEF(0x0), FLOAT(41.18798828125), UNDEF(0x0), FLOAT(314.427001953125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_16_00

    CallFunction("EVENT_BEGIN", [INT(531)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-20.285995483398438), FLOAT(41.618988037109375), FLOAT(394.4609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-21.617996215820312), FLOAT(41.00599670410156), FLOAT(387.4609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_0063'])
    CallFunction("PTRT_LOAD", [INT(1), 'vis3_0063_01'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_020', INT(0)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(65), '', '', INT(0)])
    CallFunction("chr_create", [INT(106), '', '', INT(0)])
    CallFunction("chr_create", [INT(118), '', '', INT(0)])
    CallFunction("chr_create", [INT(119), '', '', INT(0)])
    CallFunction("chr_create", [INT(5258), '', '', INT(0)])
    CallFunction("chr_create", [INT(11090), '', '', INT(0)])
    CallFunction("chr_create", [INT(5351), '', '', INT(0)])
    CallFunction("chr_create", [INT(5150), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0660', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0660_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0660', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0660_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0660', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr0661', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr0661_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr0660', '', INT(0)])
    CallFunction("chr_create", [INT(40309), 'chr5660', '', INT(0)])
    CallFunction("chr_create", [INT(40310), 'chr5660_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40311), 'chr0830', '', INT(0)])
    CallFunction("chr_create", [INT(40312), 'chr0835', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0795_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0795_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0795_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40457), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40458), 'chr0795_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40459), 'chr0795_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40460), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40461), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40462), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40463), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40464), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40465), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("chr_create", [INT(40561), 'vcar070', '', INT(0)])
    CallFunction("chr_create", [INT(40562), 'vcar070', '', INT(0)])
    CallFunction("chr_create", [INT(40563), 'vcar026', '', INT(0)])
    CallFunction("chr_create", [INT(40564), 'vcar026', '', INT(0)])
    CallFunction("chr_create", [INT(40565), 'vcar026', '', INT(0)])
    CallFunction("chr_create", [INT(40566), 'vcar026', '', INT(0)])
    CallFunction("chr_create", [INT(40567), 'vcar026', '', INT(0)])
    CallFunction("chr_create", [INT(40568), 'vcar023', '', INT(0)])
    CallFunction("chr_create", [INT(40569), 'vcar023', '', INT(0)])
    CallFunction("chr_create", [INT(40570), 'vcar023', '', INT(0)])
    CallFunction("chr_create", [INT(40571), 'vbike041', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(106), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(118), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(119), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5258), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11090), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5351), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5150), INT(0), INT(0)])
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
    CallFunction("event_entry_chr", [INT(40311), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40312), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40457), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40458), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40459), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40460), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40461), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40462), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40463), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40464), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40465), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40561), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40562), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40563), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40564), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40565), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40566), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40567), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40568), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40569), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40570), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40571), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(5), 'chr0006_c05', INT(0)])
    CallFunction("chr_change_skin", [INT(62), 'chr5113_c04', INT(0)])
    CallFunction("chr_set_display_name", [INT(40301), 'Policial'])
    CallFunction("chr_set_display_name", [INT(40302), 'Policial'])
    CallFunction("chr_set_display_name", [INT(40451), 'Membro da Heiyue'])
    CallFunction("chr_set_display_name", [INT(40452), 'Membro da Heiyue'])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(11), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(1), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point8', 'AniEv55185', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(5), INT(10003), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(64), INT(8)])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("CHR_ERASE", [INT(62)])
    CallFunction("CHR_ERASE", [INT(64)])
    CallFunction("CHR_ERASE", [INT(65)])
    CallFunction("CHR_ERASE", [INT(106)])
    CallFunction("CHR_ERASE", [INT(118)])
    CallFunction("CHR_ERASE", [INT(119)])
    CallFunction("CHR_ERASE", [INT(5258)])
    CallFunction("CHR_ERASE", [INT(11090)])
    CallFunction("CHR_ERASE", [INT(5351)])
    CallFunction("CHR_ERASE", [INT(5150)])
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
    CallFunction("CHR_ERASE", [INT(40311)])
    CallFunction("CHR_ERASE", [INT(40312)])
    CallFunction("CHR_ERASE", [INT(40451)])
    CallFunction("CHR_ERASE", [INT(40452)])
    CallFunction("CHR_ERASE", [INT(40453)])
    CallFunction("CHR_ERASE", [INT(40454)])
    CallFunction("CHR_ERASE", [INT(40455)])
    CallFunction("CHR_ERASE", [INT(40456)])
    CallFunction("CHR_ERASE", [INT(40457)])
    CallFunction("CHR_ERASE", [INT(40458)])
    CallFunction("CHR_ERASE", [INT(40459)])
    CallFunction("CHR_ERASE", [INT(40460)])
    CallFunction("CHR_ERASE", [INT(40461)])
    CallFunction("CHR_ERASE", [INT(40462)])
    CallFunction("CHR_ERASE", [INT(40463)])
    CallFunction("CHR_ERASE", [INT(40464)])
    CallFunction("CHR_ERASE", [INT(40465)])
    CallFunction("CHR_ERASE", [INT(40561)])
    CallFunction("CHR_ERASE", [INT(40562)])
    CallFunction("CHR_ERASE", [INT(40563)])
    CallFunction("CHR_ERASE", [INT(40564)])
    CallFunction("CHR_ERASE", [INT(40565)])
    CallFunction("CHR_ERASE", [INT(40566)])
    CallFunction("CHR_ERASE", [INT(40567)])
    CallFunction("CHR_ERASE", [INT(40568)])
    CallFunction("CHR_ERASE", [INT(40569)])
    CallFunction("CHR_ERASE", [INT(40570)])
    CallFunction("CHR_ERASE", [INT(40571)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0), INT(1)])
    Command("SetAnimation", [INT(10003), INT(2), 'AniRun', INT(0), INT(1)])
    CallFunction("chr_set_stand_type", [INT(10003), INT(1), multiply(FLOAT(0.0599999874830246), INT(2)), multiply(FLOAT(0.8999998569488525), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40561), INT(1), multiply(FLOAT(0.9399998188018799), INT(2)), multiply(FLOAT(1.0299997329711914), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40562), INT(1), multiply(FLOAT(0.9399998188018799), INT(2)), multiply(FLOAT(1.0299997329711914), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40563), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40564), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40565), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40566), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40567), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40568), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40569), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40570), INT(1), multiply(FLOAT(0.929999828338623), INT(2)), multiply(FLOAT(1.364999771118164), INT(2))])
    CallFunction("chr_set_flag", [INT(10002), INT(16)])
    CallFunction("chr_set_flag", [INT(10003), INT(16)])
    CallFunction("chr_set_stealth", [INT(64), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(65), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(118), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(119), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5351), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11090), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40311), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40312), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40451), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40452), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40453), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40454), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40455), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40456), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40457), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40458), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40459), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40460), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(40461), INT(2), 'AniEvRyoteSiriLoop', INT(0), FLOAT(1.049999713897705)])
    Command("SetAnimation", [INT(40462), INT(2), 'AniEvRyoteSiriLoop', INT(0), FLOAT(1.0099997520446777)])
    Command("SetAnimation", [INT(40463), INT(2), 'AniEvRyoteSiriLoop', INT(0), FLOAT(1.0299997329711914)])
    Command("SetAnimation", [INT(40464), INT(2), 'AniEvRyoteSiriLoop', INT(0), FLOAT(1.0199999809265137)])
    Command("SetAnimation", [INT(40465), INT(2), 'AniEvRyoteSiriLoop', INT(0), FLOAT(1.0399999618530273)])
    CallFunction("chr_set_stealth", [INT(40461), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40462), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40463), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40464), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40465), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(1), 'RightElbowRoll'])
    CallFunction("chr_create_joint_controller", [INT(1), 'LeftElbowRoll'])
    CallFunction("chr_create_joint_controller", [INT(1), 'LeftForeArm'])
    CallFunction("chr_create_joint_controller", [INT(1), 'RightForeArm'])
    CallFunction("chr_create_joint_controller", [INT(1), 'LeftArm'])
    CallFunction("chr_create_joint_controller", [INT(1), 'RightArm'])
    CallFunction("chr_attach_chr", [INT(40571), '', INT(19), INT(0), INT(0), FLOAT(-0.0059999991208314896)])
    CallFunction("chr_attach_chr", [INT(40571), '', INT(62), INT(0), INT(0), FLOAT(-0.5439999103546143)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEv78085', INT(0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEv78085', INT(0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(-17.665000915527344), FLOAT(42.19499206542969), FLOAT(427.6729736328125), FLOAT(197.87896728515625)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(-12.284000396728516), FLOAT(42.18299865722656), FLOAT(438.4859619140625), FLOAT(209.9129638671875)])
    CallFunction("chr_set_pos", [INT(40561), FLOAT(-18.62999725341797), FLOAT(42.22200012207031), FLOAT(415.9189453125), FLOAT(189.343994140625)])
    CallFunction("chr_set_pos", [INT(40562), FLOAT(-17.108993530273438), FLOAT(42.345001220703125), FLOAT(423.927001953125), FLOAT(194.531982421875)])
    CallFunction("chr_set_pos", [INT(40563), FLOAT(-22.25499725341797), FLOAT(42.11299133300781), FLOAT(418.095947265625), FLOAT(187.6099853515625)])
    CallFunction("chr_set_pos", [INT(40564), FLOAT(-22.376998901367188), FLOAT(42.42900085449219), FLOAT(425.472900390625), FLOAT(194.75396728515625)])
    CallFunction("chr_set_pos", [INT(40565), FLOAT(-16.266998291015625), FLOAT(42.40199279785156), FLOAT(437.8428955078125), FLOAT(205.136962890625)])
    CallFunction("chr_set_pos", [INT(40566), FLOAT(-11.807998657226562), FLOAT(42.183990478515625), FLOAT(442.7469482421875), FLOAT(214.41400146484375)])
    CallFunction("chr_set_pos", [INT(40567), FLOAT(-6.62299919128418), FLOAT(42.26499938964844), FLOAT(446.6759033203125), FLOAT(217.14495849609375)])
    CallFunction("chr_set_pos", [INT(40568), FLOAT(-17.154998779296875), FLOAT(42.16600036621094), FLOAT(431.06396484375), FLOAT(203.92498779296875)])
    CallFunction("chr_set_pos", [INT(40569), FLOAT(-8.3489990234375), FLOAT(42.22698974609375), FLOAT(450.4869384765625), FLOAT(212.7239990234375)])
    CallFunction("chr_set_pos", [INT(40570), FLOAT(-12.125999450683594), FLOAT(42.23799133300781), FLOAT(436.0), FLOAT(205.0899658203125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-21.893997192382812), FLOAT(40.76499938964844), FLOAT(387.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-21.893997192382812), FLOAT(40.76499938964844), FLOAT(387.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-24.893997192382812), FLOAT(40.207000732421875), FLOAT(387.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-25.893997192382812), FLOAT(40.22599792480469), FLOAT(387.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-24.393997192382812), FLOAT(40.240997314453125), FLOAT(388.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5150), FLOAT(-23.893997192382812), FLOAT(40.2869873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-23.393997192382812), FLOAT(40.25099182128906), FLOAT(388.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5351), FLOAT(-25.393997192382812), FLOAT(40.25799560546875), FLOAT(388.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-22.393997192382812), FLOAT(40.938995361328125), FLOAT(388.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-22.893997192382812), FLOAT(40.30198669433594), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(-21.893997192382812), FLOAT(40.925994873046875), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-24.893997192382812), FLOAT(40.292999267578125), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-25.893997192382812), FLOAT(40.31498718261719), FLOAT(389.85498046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40461), FLOAT(-12.801998138427734), FLOAT(39.72599792480469), FLOAT(321.2340087890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40462), FLOAT(-11.866996765136719), FLOAT(39.72499084472656), FLOAT(320.7939453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40463), FLOAT(-10.822998046875), FLOAT(39.74299621582031), FLOAT(321.219970703125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40464), FLOAT(-12.1719970703125), FLOAT(39.73699951171875), FLOAT(321.992919921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40465), FLOAT(-11.31399917602539), FLOAT(39.743988037109375), FLOAT(321.8729248046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40571), FLOAT(-14.262996673583984), FLOAT(39.81498718261719), FLOAT(340.7269287109375), FLOAT(165.66094970703125)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-19.53699493408203), FLOAT(41.42498779296875), FLOAT(394.2769775390625), INT(6), INT(0), INT(-1)])
    CallFunction("chr_curve_reset", [INT(10002)])
    CallFunction("chr_curve_add", [INT(10002), FLOAT(-21.696998596191406), FLOAT(42.063995361328125), FLOAT(415.1739501953125)])
    CallFunction("chr_curve_add", [INT(10002), FLOAT(-19.54999542236328), FLOAT(41.45298767089844), FLOAT(400.8629150390625)])
    CallFunction("chr_curve_add", [INT(10002), FLOAT(-19.4949951171875), FLOAT(40.09098815917969), FLOAT(380.333984375)])
    CallFunction("chr_curve_to", [INT(10002), FLOAT(10.0), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(10002), INT(0), INT(5)])
    CallFunction("chr_adjust_motion_speed_by_move_to_speed", [INT(10002), FLOAT(0.0), FLOAT(10.0), FLOAT(0.0), FLOAT(1.5)])
    CallFunction("chr_curve_reset", [INT(10003)])
    CallFunction("chr_curve_add", [INT(10003), FLOAT(-16.093994140625), FLOAT(42.18299865722656), FLOAT(431.8629150390625)])
    CallFunction("chr_curve_add", [INT(10003), FLOAT(-22.26099395751953), FLOAT(42.03900146484375), FLOAT(413.06689453125)])
    CallFunction("chr_curve_add", [INT(10003), FLOAT(-19.57799530029297), FLOAT(41.06498718261719), FLOAT(396.8409423828125)])
    CallFunction("chr_curve_add", [INT(10003), FLOAT(-20.457000732421875), FLOAT(40.04499816894531), FLOAT(378.1009521484375)])
    CallFunction("chr_curve_to", [INT(10003), FLOAT(9.0), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(10003), INT(0), INT(5)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43000)])
    CallFunction("sound_stop_se", [INT(40190), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40500), FLOAT(-3.0), INT(3), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5224), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_effect_coordinate", [INT(1200), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), '10 de Julho, 17:50'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-2.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40500), INT(2)])
    CallFunction("sound_play_se", [INT(40507), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42066), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(10002), INT(0)])
    CallFunction("chr_stop_move", [INT(10003), INT(0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(-21.16399383544922), FLOAT(40.2449951171875), FLOAT(382.3929443359375), FLOAT(187.8499755859375)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(-21.27599334716797), FLOAT(40.532989501953125), FLOAT(386.64794921875), FLOAT(209.37896728515625)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(0), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(1), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(2), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(3), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(6), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(4), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(10), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(11), INT(10002)])
    CallFunction("CHR_RESET_BIKE_RIDE", [INT(5), INT(10003)])
    CallFunction("chr_change_skin", [INT(5), '', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-14.518997192382812), FLOAT(40.11799621582031), FLOAT(377.8699951171875), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-15.652999877929688), FLOAT(40.10198974609375), FLOAT(378.0880126953125), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-17.995994567871094), FLOAT(40.14599609375), FLOAT(377.6229248046875), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-13.7969970703125), FLOAT(40.07398986816406), FLOAT(378.532958984375), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-17.782997131347656), FLOAT(40.16400146484375), FLOAT(379.3509521484375), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-12.784000396728516), FLOAT(40.05999755859375), FLOAT(378.4110107421875), FLOAT(167.49200439453125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-14.463996887207031), FLOAT(40.05198669433594), FLOAT(378.968994140625), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-16.733993530273438), FLOAT(40.15699768066406), FLOAT(377.6119384765625), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-16.453994750976562), FLOAT(40.08299255371094), FLOAT(380.54296875), FLOAT(137.927001953125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-16.982994079589844), FLOAT(41.144989013671875), FLOAT(379.408935546875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.697998046875), FLOAT(40.128997802734375), FLOAT(380.18994140625), FLOAT(180.0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-14.479999542236328), FLOAT(40.71299743652344), FLOAT(364.1968994140625), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40510), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-17.695999145507812), FLOAT(40.13499450683594), FLOAT(378.77099609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(-15.403999328613281), FLOAT(40.0469970703125), FLOAT(379.3709716796875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_end_turn", [INT(10), FLOAT(171.489990234375), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_40"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_40")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_41"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_41")

    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.454998016357422), FLOAT(41.305999755859375), FLOAT(378.1019287109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.404998779296875), FLOAT(-53.30198669433594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6969995498657227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.991999626159668), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(-30), FLOAT(0.5)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', 'Que diabos tá acontecendo aqui...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Olha só pra todos esses carros...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(11), FLOAT(-15.474998474121094), FLOAT(40.01399230957031), FLOAT(371.9208984375), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-18.225997924804688), FLOAT(40.02299499511719), FLOAT(373.2469482421875), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.51799774169922), FLOAT(41.41499328613281), FLOAT(367.845947265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.726997375488281), FLOAT(42.30299377441406), FLOAT(384.302978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.946998596191406), FLOAT(40.45500183105469), FLOAT(366.3819580078125), INT(7), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(64)])
    CallFunction("CHR_SHOW", [INT(65)])
    CallFunction("chr_set_stealth", [INT(64), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(65), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_move_to", [INT(64), FLOAT(-16.982994079589844), FLOAT(41.144989013671875), FLOAT(377.8900146484375), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(65), FLOAT(-18.363998413085938), FLOAT(40.01899719238281), FLOAT(377.221923828125), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneSousa'])
    CallFunction("chr_look_dir", [INT(11), INT(0), INT(-50), FLOAT(0.5)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneSousaEnd', INT(-1), INT(1), INT(64)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-17.9949951171875), FLOAT(41.235992431640625), FLOAT(373.60595703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.0739994049072266), FLOAT(25.044998168945312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9839997291564941), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(3.0)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(-25), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(2), INT(0), INT(35), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(65), INT(2), 'AniEv82015'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'Tem exatamente trinta aqui. Exatamente quantos a gente', INT(10), 'estava rastreando.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-14.417999267578125), FLOAT(41.48399353027344), FLOAT(378.8629150390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.513999938964844), FLOAT(34.80499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0679998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-16.982994079589844), FLOAT(41.144989013671875), FLOAT(377.8900146484375), FLOAT(157.79296875)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'O escaneamento biométrico não deu resultados. Não acredito que', INT(10), 'alguém ainda esteja aqui nos carros.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-17.01799774169922), FLOAT(41.451995849609375), FLOAT(377.9359130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.40599989891052246), FLOAT(-125.03500366210938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1040000915527344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(5150), FLOAT(-0.559999942779541), FLOAT(40.00898742675781), FLOAT(354.283935546875), FLOAT(325.0499267578125)])
    CallFunction("sound_play_se", [INT(41077), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(64), '<#E_0#M_0#B_0>', INT(11), INT(44906), 'Conduzindo busca de médio alcance... Apenas uma forma de vida', INT(10), 'detectada num raio de 200 arges.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(64), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(64), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#E[#70sFE[autoEE]]#M_2#B_0><K>', 'Hã? Só uma?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CHR_SHOW", [INT(5150)])
    CallFunction("chr_look_chr", [INT(5150), INT(0), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(5150), 'Voz'])
    Command("Cmd_text_06", [INT(5150), '<#E_8#M_A#B_0>', 'V-Vocês estão todos aqui?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(5150), ''])
    CallFunction("chr_move_to", [INT(5150), FLOAT(-1.3979997634887695), FLOAT(40.00898742675781), FLOAT(355.48291015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.7709999084472656), FLOAT(41.688995361328125), FLOAT(355.4119873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.3869996070861816), FLOAT(41.19499206542969), FLOAT(357.117919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.484999656677246), FLOAT(41.52699279785156), FLOAT(355.3709716796875), INT(2), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(65), INT(2), 'AniWait', INT(0), INT(1)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(11), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(5150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(5150), FLOAT(0.5)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneLookEnd'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.078998565673828), FLOAT(41.41099548339844), FLOAT(373.4659423828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.295999526977539), FLOAT(-91.90899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.344999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(7.0), FLOAT(2.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.666000366210938), FLOAT(40.0), FLOAT(374.81689453125), FLOAT(154.7769775390625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-13.430999755859375), FLOAT(40.0), FLOAT(374.2879638671875), FLOAT(134.0419921875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.591999053955078), FLOAT(40.0), FLOAT(373.0899658203125), FLOAT(96.17999267578125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-11.944000244140625), FLOAT(40.00799560546875), FLOAT(375.47998046875), FLOAT(171.49200439453125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.358997344970703), FLOAT(40.0), FLOAT(374.239990234375), FLOAT(120.948974609375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-11.036998748779297), FLOAT(40.0), FLOAT(374.9849853515625), FLOAT(191.760986328125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-12.611000061035156), FLOAT(40.00799560546875), FLOAT(375.9158935546875), FLOAT(166.19195556640625)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-13.543998718261719), FLOAT(40.00299072265625), FLOAT(375.1689453125), FLOAT(144.375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.782997131347656), FLOAT(40.0), FLOAT(373.554931640625), FLOAT(102.75799560546875)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-15.093997955322266), FLOAT(41.144989013671875), FLOAT(374.9139404296875), FLOAT(123.0479736328125)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-15.722999572753906), FLOAT(40.0), FLOAT(373.68701171875), FLOAT(122.88400268554688)])
    CallFunction("chr_set_pos", [INT(5150), FLOAT(-11.251998901367188), FLOAT(40.0), FLOAT(371.89794921875), FLOAT(329.10498046875)])
    CallFunction("chr_update", [INT(0)])
    CallFunction("chr_update", [INT(1)])
    CallFunction("chr_update", [INT(2)])
    CallFunction("chr_update", [INT(3)])
    CallFunction("chr_update", [INT(4)])
    CallFunction("chr_update", [INT(5)])
    CallFunction("chr_update", [INT(6)])
    CallFunction("chr_update", [INT(10)])
    CallFunction("chr_update", [INT(11)])
    CallFunction("chr_update", [INT(5150)])
    CallFunction("chr_look_chr", [INT(0), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(5150), INT(0)])
    CallFunction("chr_look_chr", [INT(65), INT(5150), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(0), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(1), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(2), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(3), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(6), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(4), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(10), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(5), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(11), INT(10), INT(1)])
    CallFunction("chr_move_to", [INT(5150), FLOAT(-12.04800033569336), FLOAT(40.0), FLOAT(373.22900390625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(11), '<#L_0#G[2]#M_A#B_0>', 'Fico feliz que esteja seguro, senhor!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(5150), '#E[9]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(5150), INT(11), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_wait_move", [INT(5150)])
    CallFunction("camera_lookat", [FLOAT(-12.160999298095703), FLOAT(41.52699279785156), FLOAT(373.2340087890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.8639984130859375), FLOAT(162.09100341796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3409996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5150), '<#E_8#M_A#B_0>', 'Sim, graças ao seu aviso. Mal tive tempo de', INT(10), 'encontrar um lugar para me esconder.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(5150), '#E[9]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(5150), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(5150), '<#E_8#M_2#B_0>', 'Quando aquele grupo chegou, eles foram direto para', INT(10), 'o portão e o forçaram a abrir.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.069999694824219), FLOAT(40.25498962402344), FLOAT(343.222900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-10.770999908447266), FLOAT(40.71099853515625), FLOAT(350.679931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.904998779296875), FLOAT(41.26300048828125), FLOAT(342.8089599609375), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-13.37099838256836), FLOAT(41.27398681640625), FLOAT(343.1119384765625), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_E#M_2#B_0><K>', 'Não com as mãos, com certeza...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0><K>', 'Assumindo que nenhum deles era artista marcial treinado no', INT(10), 'uso de chi, então as mãos deles provavelmente estão bem machucadas', INT(10), 'agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.673999786376953), FLOAT(41.57099914550781), FLOAT(374.7340087890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.26399993896484375), FLOAT(-88.38897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1770000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.67300033569336), FLOAT(41.572998046875), FLOAT(374.783935546875), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(40561)])
    CallFunction("CHR_SHOW", [INT(40562)])
    CallFunction("CHR_SHOW", [INT(40563)])
    CallFunction("CHR_SHOW", [INT(40564)])
    CallFunction("CHR_SHOW", [INT(40565)])
    CallFunction("CHR_SHOW", [INT(40566)])
    CallFunction("CHR_SHOW", [INT(40567)])
    CallFunction("CHR_SHOW", [INT(40568)])
    CallFunction("CHR_SHOW", [INT(40569)])
    CallFunction("CHR_SHOW", [INT(40570)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41085), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41096), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41096), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5150), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E[3#30w2[autoE2]]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(0), FLOAT(345.7889404296875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(1), FLOAT(351.0880126953125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_face", [INT(2), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(2), FLOAT(352.4879150390625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(65), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_face", [INT(3), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(3), FLOAT(336.94091796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(64), FLOAT(352.743896484375), FLOAT(170.0), INT(2), INT(3)])
    CallFunction("chr_turn_to", [INT(65), FLOAT(353.8939208984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_face", [INT(4), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(4), FLOAT(348.534912109375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(341.908935546875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(350.406005859375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_face", [INT(10), '#L[1#30w0[autoL0]]#G[2]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(10), FLOAT(357.2879638671875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-16.610000610351562), FLOAT(41.90199279785156), FLOAT(392.9649658203125), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(350.158935546875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.116996765136719), FLOAT(41.48899841308594), FLOAT(375.117919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-10.395000457763672), FLOAT(41.865997314453125), FLOAT(370.740966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.666999816894531), FLOAT(41.805999755859375), FLOAT(375.2689208984375), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(40523), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_curve_reset", [INT(40561)])
    CallFunction("chr_curve_add", [INT(40561), FLOAT(-19.044998168945312), FLOAT(42.22200012207031), FLOAT(413.39794921875)])
    CallFunction("chr_curve_add", [INT(40561), FLOAT(-15.632999420166016), FLOAT(41.01399230957031), FLOAT(396.177001953125)])
    CallFunction("chr_curve_add", [INT(40561), FLOAT(-7.917999267578125), FLOAT(40.412994384765625), FLOAT(381.64892578125)])
    CallFunction("chr_curve_to", [INT(40561), add(FLOAT(8.0), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40561), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40563)])
    CallFunction("chr_curve_add", [INT(40563), FLOAT(-22.61699676513672), FLOAT(42.06199645996094), FLOAT(415.385009765625)])
    CallFunction("chr_curve_add", [INT(40563), FLOAT(-20.25499725341797), FLOAT(41.08099365234375), FLOAT(395.8079833984375)])
    CallFunction("chr_curve_add", [INT(40563), FLOAT(-11.785999298095703), FLOAT(40.24299621582031), FLOAT(382.282958984375)])
    CallFunction("chr_curve_to", [INT(40563), add(FLOAT(8.0), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40563), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40562)])
    CallFunction("chr_curve_add", [INT(40562), FLOAT(-17.66699981689453), FLOAT(42.22200012207031), FLOAT(421.77392578125)])
    CallFunction("chr_curve_add", [INT(40562), FLOAT(-17.587997436523438), FLOAT(41.76399230957031), FLOAT(403.366943359375)])
    CallFunction("chr_curve_add", [INT(40562), FLOAT(-9.891998291015625), FLOAT(40.467987060546875), FLOAT(386.4429931640625)])
    CallFunction("chr_curve_to", [INT(40562), add(FLOAT(7.69999885559082), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40562), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40564)])
    CallFunction("chr_curve_add", [INT(40564), FLOAT(-22.797996520996094), FLOAT(42.38800048828125), FLOAT(423.8729248046875)])
    CallFunction("chr_curve_add", [INT(40564), FLOAT(-22.070999145507812), FLOAT(41.66899108886719), FLOAT(403.5789794921875)])
    CallFunction("chr_curve_add", [INT(40564), FLOAT(-15.597000122070312), FLOAT(40.105987548828125), FLOAT(381.1009521484375)])
    CallFunction("chr_curve_to", [INT(40564), add(FLOAT(7.5), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40564), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40568)])
    CallFunction("chr_curve_add", [INT(40568), FLOAT(-18.727996826171875), FLOAT(42.19499206542969), FLOAT(427.5198974609375)])
    CallFunction("chr_curve_add", [INT(40568), FLOAT(-20.508995056152344), FLOAT(41.93699645996094), FLOAT(408.804931640625)])
    CallFunction("chr_curve_add", [INT(40568), FLOAT(-14.25899887084961), FLOAT(40.46299743652344), FLOAT(387.179931640625)])
    CallFunction("chr_curve_to", [INT(40568), add(FLOAT(7.399999618530273), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40568), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40570)])
    CallFunction("chr_curve_add", [INT(40570), FLOAT(-14.48699951171875), FLOAT(42.24198913574219), FLOAT(430.9569091796875)])
    CallFunction("chr_curve_add", [INT(40570), FLOAT(-18.91899871826172), FLOAT(42.197998046875), FLOAT(415.762939453125)])
    CallFunction("chr_curve_add", [INT(40570), FLOAT(-13.09499740600586), FLOAT(40.717987060546875), FLOAT(392.02294921875)])
    CallFunction("chr_curve_to", [INT(40570), add(FLOAT(7.0), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40570), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40565)])
    CallFunction("chr_curve_add", [INT(40565), FLOAT(-17.826995849609375), FLOAT(42.4119873046875), FLOAT(434.5189208984375)])
    CallFunction("chr_curve_add", [INT(40565), FLOAT(-21.29399871826172), FLOAT(42.06298828125), FLOAT(415.81591796875)])
    CallFunction("chr_curve_add", [INT(40565), FLOAT(-17.506996154785156), FLOAT(40.6510009765625), FLOAT(388.3629150390625)])
    CallFunction("chr_curve_to", [INT(40565), add(FLOAT(7.0), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40565), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40566)])
    CallFunction("chr_curve_add", [INT(40566), FLOAT(-15.161998748779297), FLOAT(42.188995361328125), FLOAT(434.3629150390625)])
    CallFunction("chr_curve_add", [INT(40566), FLOAT(-18.91899871826172), FLOAT(42.149993896484375), FLOAT(422.0150146484375)])
    CallFunction("chr_curve_add", [INT(40566), FLOAT(-16.968994140625), FLOAT(40.82798767089844), FLOAT(394.3179931640625)])
    CallFunction("chr_curve_to", [INT(40566), add(FLOAT(6.799999237060547), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40566), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40567)])
    CallFunction("chr_curve_add", [INT(40567), FLOAT(-13.833999633789062), FLOAT(42.26499938964844), FLOAT(431.6409912109375)])
    CallFunction("chr_curve_add", [INT(40567), FLOAT(-18.833999633789062), FLOAT(42.201995849609375), FLOAT(416.6119384765625)])
    CallFunction("chr_curve_add", [INT(40567), FLOAT(-15.194999694824219), FLOAT(41.447998046875), FLOAT(399.3900146484375)])
    CallFunction("chr_curve_to", [INT(40567), add(FLOAT(6.5), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40567), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40567)])
    CallFunction("chr_curve_add", [INT(40567), FLOAT(-13.833999633789062), FLOAT(42.26499938964844), FLOAT(431.6409912109375)])
    CallFunction("chr_curve_add", [INT(40567), FLOAT(-18.833999633789062), FLOAT(42.201995849609375), FLOAT(416.6119384765625)])
    CallFunction("chr_curve_add", [INT(40567), FLOAT(-15.194999694824219), FLOAT(41.447998046875), FLOAT(399.3900146484375)])
    CallFunction("chr_curve_to", [INT(40567), add(FLOAT(6.399999618530273), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40567), INT(0), INT(3)])
    CallFunction("chr_curve_reset", [INT(40569)])
    CallFunction("chr_curve_add", [INT(40569), FLOAT(-15.12399673461914), FLOAT(42.20500183105469), FLOAT(434.9459228515625)])
    CallFunction("chr_curve_add", [INT(40569), FLOAT(-22.060997009277344), FLOAT(42.08599853515625), FLOAT(419.8948974609375)])
    CallFunction("chr_curve_add", [INT(40569), FLOAT(-19.53699493408203), FLOAT(41.20298767089844), FLOAT(399.18798828125)])
    CallFunction("chr_curve_to", [INT(40569), add(FLOAT(6.299999237060547), INT(2)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40569), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40563), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.380996704101562), FLOAT(41.468994140625), FLOAT(375.3369140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.668999671936035), FLOAT(-150.69097900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9389996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-9.403999328613281), FLOAT(40.23199462890625), FLOAT(379.7659912109375), FLOAT(213.031005859375)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-13.166000366210938), FLOAT(40.13099670410156), FLOAT(380.9189453125), FLOAT(162.115966796875)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-12.845996856689453), FLOAT(40.11698913574219), FLOAT(380.1448974609375), FLOAT(172.19598388671875)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-5.802999496459961), FLOAT(40.355987548828125), FLOAT(380.2919921875), FLOAT(232.093994140625)])
    CallFunction("chr_set_pos", [INT(5351), FLOAT(-6.597999572753906), FLOAT(40.571990966796875), FLOAT(382.8409423828125), FLOAT(161.553955078125)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-9.784000396728516), FLOAT(40.3489990234375), FLOAT(382.159912109375), FLOAT(174.00994873046875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-13.303997039794922), FLOAT(40.16899108886719), FLOAT(382.10400390625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-13.006999969482422), FLOAT(40.162994384765625), FLOAT(381.593994140625), FLOAT(164.71295166015625)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-16.807998657226562), FLOAT(40.07398986816406), FLOAT(380.1429443359375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-17.583999633789062), FLOAT(40.072998046875), FLOAT(379.552978515625), FLOAT(184.30999755859375)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-17.600997924804688), FLOAT(40.21699523925781), FLOAT(383.2279052734375), FLOAT(159.42498779296875)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-18.042999267578125), FLOAT(40.266998291015625), FLOAT(384.0269775390625), FLOAT(162.406982421875)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-17.412994384765625), FLOAT(40.28599548339844), FLOAT(385.0570068359375), FLOAT(184.71697998046875)])
    CallFunction("CHR_SHOW", [INT(106)])
    CallFunction("CHR_SHOW", [INT(118)])
    CallFunction("CHR_SHOW", [INT(119)])
    CallFunction("CHR_SHOW", [INT(5258)])
    CallFunction("CHR_SHOW", [INT(11090)])
    CallFunction("CHR_SHOW", [INT(5351)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40302)])
    CallFunction("CHR_SHOW", [INT(40303)])
    CallFunction("CHR_SHOW", [INT(40304)])
    CallFunction("CHR_SHOW", [INT(40305)])
    CallFunction("CHR_SHOW", [INT(40306)])
    CallFunction("CHR_SHOW", [INT(40307)])
    CallFunction("CHR_SHOW", [INT(40308)])
    CallFunction("CHR_SHOW", [INT(40309)])
    CallFunction("CHR_SHOW", [INT(40310)])
    CallFunction("CHR_SHOW", [INT(40311)])
    CallFunction("CHR_SHOW", [INT(40312)])
    CallFunction("CHR_SHOW", [INT(40451)])
    CallFunction("CHR_SHOW", [INT(40452)])
    CallFunction("CHR_SHOW", [INT(40453)])
    CallFunction("CHR_SHOW", [INT(40454)])
    CallFunction("CHR_SHOW", [INT(40455)])
    CallFunction("CHR_SHOW", [INT(40456)])
    CallFunction("CHR_SHOW", [INT(40457)])
    CallFunction("CHR_SHOW", [INT(40458)])
    CallFunction("CHR_SHOW", [INT(40459)])
    CallFunction("CHR_SHOW", [INT(40460)])
    CallFunction("chr_stop_move", [INT(40561), INT(0)])
    CallFunction("chr_stop_move", [INT(40562), INT(0)])
    CallFunction("chr_stop_move", [INT(40563), INT(0)])
    CallFunction("chr_stop_move", [INT(40564), INT(0)])
    CallFunction("chr_stop_move", [INT(40565), INT(0)])
    CallFunction("chr_stop_move", [INT(40566), INT(0)])
    CallFunction("chr_stop_move", [INT(40567), INT(0)])
    CallFunction("chr_stop_move", [INT(40568), INT(0)])
    CallFunction("chr_stop_move", [INT(40569), INT(0)])
    CallFunction("chr_stop_move", [INT(40570), INT(0)])
    CallFunction("chr_set_pos", [INT(40561), FLOAT(-7.917999267578125), FLOAT(40.412994384765625), FLOAT(381.64892578125), FLOAT(151.79095458984375)])
    CallFunction("chr_set_pos", [INT(40562), FLOAT(-9.891998291015625), FLOAT(40.464996337890625), FLOAT(386.4429931640625), FLOAT(155.0889892578125)])
    CallFunction("chr_set_pos", [INT(40563), FLOAT(-11.785999298095703), FLOAT(40.24699401855469), FLOAT(382.282958984375), FLOAT(147.42498779296875)])
    CallFunction("chr_set_pos", [INT(40564), FLOAT(-15.177997589111328), FLOAT(40.11299133300781), FLOAT(381.2369384765625), FLOAT(161.9849853515625)])
    CallFunction("chr_set_pos", [INT(40565), FLOAT(-17.506996154785156), FLOAT(40.4739990234375), FLOAT(388.3629150390625), FLOAT(171.80999755859375)])
    CallFunction("chr_set_pos", [INT(40566), FLOAT(-16.968994140625), FLOAT(40.84599304199219), FLOAT(394.3179931640625), FLOAT(175.76397705078125)])
    CallFunction("chr_set_pos", [INT(40567), FLOAT(-15.194999694824219), FLOAT(41.444000244140625), FLOAT(399.3900146484375), FLOAT(167.75299072265625)])
    CallFunction("chr_set_pos", [INT(40568), FLOAT(-14.25899887084961), FLOAT(40.365997314453125), FLOAT(387.179931640625), FLOAT(163.58599853515625)])
    CallFunction("chr_set_pos", [INT(40569), FLOAT(-19.53699493408203), FLOAT(41.30699157714844), FLOAT(399.18798828125), FLOAT(172.61700439453125)])
    CallFunction("chr_set_pos", [INT(40570), FLOAT(-13.09499740600586), FLOAT(40.717987060546875), FLOAT(392.02294921875), FLOAT(165.927978515625)])
    Command("Cmd_text_06", [INT(3), '<#L_0#G[2]#M_2#B_0>', 'Nossa, bem rápido pra eles. Ah, e a Heiyue está', INT(10), 'aqui também?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(3), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E[#70s32[autoE2]]#M_2#B_0>', 'Sim. Bermotti chamou todo mundo que pôde.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(119), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(118), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(106), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11090), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40451), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(0), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(119), FLOAT(-12.571998596191406), FLOAT(40.07099914550781), FLOAT(378.1448974609375), multiply(FLOAT(1.0), FLOAT(1.1999998092651367)), INT(1), INT(67108864)])
    CallFunction("chr_curve_reset", [INT(118)])
    CallFunction("chr_curve_add", [INT(118), FLOAT(-13.147998809814453), FLOAT(40.11299133300781), FLOAT(380.35791015625)])
    CallFunction("chr_curve_add", [INT(118), FLOAT(-13.122997283935547), FLOAT(40.06298828125), FLOAT(378.43994140625)])
    CallFunction("chr_curve_to", [INT(118), multiply(FLOAT(1.0), FLOAT(1.1999998092651367)), INT(1), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(118), FLOAT(178.83599853515625), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-13.303997039794922), FLOAT(40.076995849609375), FLOAT(379.177001953125), multiply(FLOAT(1.0), FLOAT(1.1999998092651367)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-11.983997344970703), FLOAT(40.110992431640625), FLOAT(378.9429931640625), multiply(FLOAT(1.0), FLOAT(1.1999998092651367)), INT(1), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(40302), FLOAT(180.0), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("chr_move_to", [INT(106), FLOAT(-10.808998107910156), FLOAT(40.08799743652344), FLOAT(377.60595703125), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(5258), FLOAT(-9.7969970703125), FLOAT(40.09199523925781), FLOAT(377.305908203125), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_curve_reset", [INT(11090)])
    CallFunction("chr_curve_add", [INT(11090), FLOAT(-9.53499984741211), FLOAT(40.28399658203125), FLOAT(380.751953125)])
    CallFunction("chr_curve_add", [INT(11090), FLOAT(-9.90999984741211), FLOAT(40.22599792480469), FLOAT(379.9549560546875)])
    CallFunction("chr_curve_add", [INT(11090), FLOAT(-10.933998107910156), FLOAT(40.115997314453125), FLOAT(378.407958984375)])
    CallFunction("chr_curve_to", [INT(11090), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(11090), FLOAT(213.511962890625), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("chr_curve_reset", [INT(5351)])
    CallFunction("chr_curve_add", [INT(5351), FLOAT(-5.77400016784668), FLOAT(40.360992431640625), FLOAT(380.3699951171875)])
    CallFunction("chr_curve_add", [INT(5351), FLOAT(-6.888999938964844), FLOAT(40.17900085449219), FLOAT(378.4769287109375)])
    CallFunction("chr_curve_add", [INT(5351), FLOAT(-9.30099868774414), FLOAT(40.05999755859375), FLOAT(375.8409423828125)])
    CallFunction("chr_curve_to", [INT(5351), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(5351), FLOAT(231.010986328125), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-17.156997680664062), FLOAT(39.998992919921875), FLOAT(374.6820068359375), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-17.93199920654297), FLOAT(40.0), FLOAT(374.0919189453125), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(40451), FLOAT(-15.391998291015625), FLOAT(40.00299072265625), FLOAT(377.3419189453125), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(40452), FLOAT(-16.08300018310547), FLOAT(40.00199890136719), FLOAT(377.159912109375), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(40453), FLOAT(-18.472000122070312), FLOAT(40.00099182128906), FLOAT(375.2799072265625), multiply(FLOAT(2.0), FLOAT(1.1999998092651367)), INT(2), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(40451), FLOAT(153.7979736328125), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("chr_set_move_end_turn", [INT(40452), FLOAT(141.41400146484375), multiply(FLOAT(120.0), FLOAT(0.5)), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_42"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(119), LoadResult(0)])

    Label("Loc_42")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_43"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(118), LoadResult(0)])

    Label("Loc_43")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_44"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(106), LoadResult(0)])

    Label("Loc_44")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_45"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5258), LoadResult(0)])

    Label("Loc_45")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_46"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5351), LoadResult(0)])

    Label("Loc_46")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_47"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11090), LoadResult(0)])

    Label("Loc_47")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_48"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40301), LoadResult(0)])

    Label("Loc_48")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_49"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40302), LoadResult(0)])

    Label("Loc_49")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_50"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40303), LoadResult(0)])

    Label("Loc_50")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_51"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40304), LoadResult(0)])

    Label("Loc_51")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_52"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40451), LoadResult(0)])

    Label("Loc_52")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_53"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40452), LoadResult(0)])

    Label("Loc_53")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_54"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40453), LoadResult(0)])

    Label("Loc_54")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-12.359996795654297), FLOAT(41.089996337890625), FLOAT(375.9639892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.05099868774414), FLOAT(-165.970947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.00899887084961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.743999481201172), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(0), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(40451), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(40451), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(106), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(40451), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(119), '<#E_6#M_2#B_0>', '<K>Ei! Para onde todos eles foram?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11090), '<#E_6#M_2#B_0>', '<KR>Será que tanta gente assim realmente entrou lá?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(119), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(118), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(106), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5258), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5351), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11090), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40301), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40302), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40451), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40452), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11090), '#E_2#M_2#B_0'])
    CallFunction("CHR_ERASE", [INT(5150)])
    CallFunction("chr_stop_move", [INT(119), INT(0)])
    CallFunction("chr_stop_move", [INT(118), INT(0)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_stop_move", [INT(106), INT(0)])
    CallFunction("chr_stop_move", [INT(5258), INT(0)])
    CallFunction("chr_stop_move", [INT(11090), INT(0)])
    CallFunction("chr_stop_move", [INT(5351), INT(0)])
    CallFunction("chr_stop_move", [INT(40303), INT(0)])
    CallFunction("chr_stop_move", [INT(40304), INT(0)])
    CallFunction("chr_stop_move", [INT(40451), INT(0)])
    CallFunction("chr_stop_move", [INT(40452), INT(0)])
    CallFunction("chr_stop_move", [INT(40453), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.459999084472656), FLOAT(39.70298767089844), FLOAT(319.677978515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.363998413085938), FLOAT(39.72499084472656), FLOAT(320.4349365234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-10.46099853515625), FLOAT(39.735992431640625), FLOAT(320.0159912109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-9.941997528076172), FLOAT(39.76300048828125), FLOAT(321.4049072265625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-12.0469970703125), FLOAT(39.73500061035156), FLOAT(321.7379150390625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-10.013999938964844), FLOAT(39.78399658203125), FLOAT(323.033935546875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-13.260997772216797), FLOAT(39.72698974609375), FLOAT(321.239013671875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-12.98299789428711), FLOAT(39.735992431640625), FLOAT(322.56494140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-14.067996978759766), FLOAT(39.71699523925781), FLOAT(320.7109375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-11.669998168945312), FLOAT(41.144989013671875), FLOAT(322.6689453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-11.073997497558594), FLOAT(39.75099182128906), FLOAT(322.0399169921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-15.861000061035156), FLOAT(39.727996826171875), FLOAT(320.2159423828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-18.374000549316406), FLOAT(39.79499816894531), FLOAT(321.1619873046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-17.69300079345703), FLOAT(39.76799011230469), FLOAT(320.5009765625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-15.064998626708984), FLOAT(39.72599792480469), FLOAT(320.7958984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5351), FLOAT(-14.862998962402344), FLOAT(39.74299621582031), FLOAT(322.5819091796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-15.652999877929688), FLOAT(39.74800109863281), FLOAT(321.888916015625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-17.258995056152344), FLOAT(39.77198791503906), FLOAT(321.4849853515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-17.862998962402344), FLOAT(39.79499816894531), FLOAT(322.118896484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-20.086997985839844), FLOAT(39.87199401855469), FLOAT(322.25390625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-17.008995056152344), FLOAT(39.78399658203125), FLOAT(322.930908203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-18.18000030517578), FLOAT(39.82798767089844), FLOAT(323.386962890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-19.180999755859375), FLOAT(39.82499694824219), FLOAT(321.6429443359375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-19.196998596191406), FLOAT(39.85398864746094), FLOAT(322.85693359375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-17.499000549316406), FLOAT(39.8179931640625), FLOAT(324.333984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-18.849998474121094), FLOAT(39.9010009765625), FLOAT(325.0589599609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-19.759994506835938), FLOAT(39.9169921875), FLOAT(324.052978515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(-16.445999145507812), FLOAT(39.75), FLOAT(321.31591796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(-16.019996643066406), FLOAT(39.76499938964844), FLOAT(323.3079833984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-14.694000244140625), FLOAT(39.75199890136719), FLOAT(324.10693359375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-13.75899887084961), FLOAT(39.74598693847656), FLOAT(324.751953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-15.902999877929688), FLOAT(39.77299499511719), FLOAT(324.7899169921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-14.093997955322266), FLOAT(39.75898742675781), FLOAT(327.875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-13.919998168945312), FLOAT(39.753997802734375), FLOAT(326.364990234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-15.150997161865234), FLOAT(39.75799560546875), FLOAT(325.3099365234375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-16.011993408203125), FLOAT(39.795989990234375), FLOAT(327.679931640625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-15.84000015258789), FLOAT(39.77699279785156), FLOAT(326.052001953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-14.93899917602539), FLOAT(39.761993408203125), FLOAT(326.5889892578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-13.13699722290039), FLOAT(39.75799560546875), FLOAT(327.2039794921875), FLOAT(180.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-12.459999084472656), FLOAT(39.644989013671875), FLOAT(316.9189453125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-11.363998413085938), FLOAT(39.66999816894531), FLOAT(317.0389404296875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-10.46099853515625), FLOAT(39.67900085449219), FLOAT(316.5909423828125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-9.941997528076172), FLOAT(39.707000732421875), FLOAT(317.8359375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-12.0469970703125), FLOAT(39.67698669433594), FLOAT(318.0869140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-10.013999938964844), FLOAT(39.727996826171875), FLOAT(319.1439208984375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-13.204998016357422), FLOAT(39.610992431640625), FLOAT(315.6719970703125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(-12.98299789428711), FLOAT(39.683990478515625), FLOAT(318.700927734375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-14.015998840332031), FLOAT(39.63800048828125), FLOAT(317.2099609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(64), FLOAT(-11.669998168945312), FLOAT(41.144989013671875), FLOAT(318.8609619140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(65), FLOAT(-11.073997497558594), FLOAT(39.70599365234375), FLOAT(318.708984375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(106), FLOAT(-15.861000061035156), FLOAT(39.66499328613281), FLOAT(317.35595703125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(118), FLOAT(-18.374000549316406), FLOAT(39.74699401855469), FLOAT(318.0689697265625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(119), FLOAT(-17.69300079345703), FLOAT(39.71598815917969), FLOAT(317.39599609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5258), FLOAT(-15.064998626708984), FLOAT(39.65699768066406), FLOAT(317.60595703125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5351), FLOAT(-14.862998962402344), FLOAT(39.67399597167969), FLOAT(318.37890625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11090), FLOAT(-15.652999877929688), FLOAT(39.69200134277344), FLOAT(318.5279541015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-17.258995056152344), FLOAT(39.72099304199219), FLOAT(318.23193359375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-17.862998962402344), FLOAT(39.748992919921875), FLOAT(318.972900390625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-20.086997985839844), FLOAT(39.80400085449219), FLOAT(318.8489990234375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-18.849998474121094), FLOAT(39.80499267578125), FLOAT(321.0439453125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40305), FLOAT(-18.18000030517578), FLOAT(39.77398681640625), FLOAT(320.10791015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40306), FLOAT(-19.180999755859375), FLOAT(39.77398681640625), FLOAT(318.447998046875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40307), FLOAT(-19.196998596191406), FLOAT(39.7919921875), FLOAT(319.5830078125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40308), FLOAT(-17.499000549316406), FLOAT(39.766998291015625), FLOAT(320.742919921875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40309), FLOAT(-17.008995056152344), FLOAT(39.73799133300781), FLOAT(319.5279541015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40310), FLOAT(-19.759994506835938), FLOAT(39.822998046875), FLOAT(320.658935546875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40311), FLOAT(-16.445999145507812), FLOAT(39.697998046875), FLOAT(318.177978515625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40312), FLOAT(-16.019996643066406), FLOAT(39.71199035644531), FLOAT(319.2569580078125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40451), FLOAT(-14.694000244140625), FLOAT(39.7139892578125), FLOAT(320.3699951171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40452), FLOAT(-13.75899887084961), FLOAT(39.71598815917969), FLOAT(320.6259765625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40453), FLOAT(-15.902999877929688), FLOAT(39.735992431640625), FLOAT(320.8179931640625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40454), FLOAT(-14.93899917602539), FLOAT(39.740997314453125), FLOAT(322.3499755859375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40455), FLOAT(-13.919998168945312), FLOAT(39.730987548828125), FLOAT(321.5599365234375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40456), FLOAT(-15.150997161865234), FLOAT(39.73500061035156), FLOAT(321.3209228515625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40457), FLOAT(-16.011993408203125), FLOAT(39.75898742675781), FLOAT(322.8079833984375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40458), FLOAT(-15.84000015258789), FLOAT(39.74800109863281), FLOAT(321.742919921875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40459), FLOAT(-14.093997955322266), FLOAT(39.735992431640625), FLOAT(322.7569580078125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40460), FLOAT(-13.13699722290039), FLOAT(39.73399353027344), FLOAT(322.5189208984375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(0), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(1), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(64), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(65), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(106), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(118), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(119), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5258), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5351), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11090), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40301), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40302), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40303), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40304), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40305), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40306), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40307), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40308), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40309), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40310), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40311), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40312), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40451), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40452), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40453), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40454), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40455), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40456), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40457), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40458), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40459), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40460), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_55"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_55")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_56"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(1), LoadResult(0)])

    Label("Loc_56")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_57"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_57")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_58"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_58")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_59"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_59")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_60"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_60")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_61"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_61")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_62"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_62")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_63"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_63")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_64"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(64), LoadResult(0)])

    Label("Loc_64")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(65), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(106), LoadResult(0)])

    Label("Loc_66")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_67"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(118), LoadResult(0)])

    Label("Loc_67")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_68"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(119), LoadResult(0)])

    Label("Loc_68")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_69"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5258), LoadResult(0)])

    Label("Loc_69")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_70"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5351), LoadResult(0)])

    Label("Loc_70")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_71"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11090), LoadResult(0)])

    Label("Loc_71")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_72"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40301), LoadResult(0)])

    Label("Loc_72")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_73"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40302), LoadResult(0)])

    Label("Loc_73")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_74"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40303), LoadResult(0)])

    Label("Loc_74")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_75"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40304), LoadResult(0)])

    Label("Loc_75")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_76"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40305), LoadResult(0)])

    Label("Loc_76")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_77"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40306), LoadResult(0)])

    Label("Loc_77")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_78"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40307), LoadResult(0)])

    Label("Loc_78")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_79"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40308), LoadResult(0)])

    Label("Loc_79")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_80"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40309), LoadResult(0)])

    Label("Loc_80")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_81"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40310), LoadResult(0)])

    Label("Loc_81")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_82"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40311), LoadResult(0)])

    Label("Loc_82")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_83"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40312), LoadResult(0)])

    Label("Loc_83")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_84"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40451), LoadResult(0)])

    Label("Loc_84")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_85"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40452), LoadResult(0)])

    Label("Loc_85")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_86"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40453), LoadResult(0)])

    Label("Loc_86")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_87"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40454), LoadResult(0)])

    Label("Loc_87")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_88"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40455), LoadResult(0)])

    Label("Loc_88")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_89"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40456), LoadResult(0)])

    Label("Loc_89")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_90"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40457), LoadResult(0)])

    Label("Loc_90")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_91"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40458), LoadResult(0)])

    Label("Loc_91")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_92"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40459), LoadResult(0)])

    Label("Loc_92")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_93"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40460), LoadResult(0)])

    Label("Loc_93")

    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.58599853515625), FLOAT(43.18998718261719), FLOAT(304.114990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-9.114997863769531), FLOAT(40.10699462890625), FLOAT(298.93798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.194999694824219), FLOAT(40.240997314453125), FLOAT(305.468994140625), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(119), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("CHR_HEAD_AROUND_R", [INT(106), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.229999542236328), FLOAT(41.02799987792969), FLOAT(315.7069091796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.799999237060547), FLOAT(-16.986000061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6459999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4559998512268066), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(11), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(6), FLOAT(0.5)])
    CallFunction("chr_wait_move", [INT(6)])
    CallFunction("SOUND_PLAY_BGM", [INT(4407), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneSousa'])
    CallFunction("wait", [FLOAT(3.5)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneSousaEnd', INT(-1), INT(1), INT(64)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.419998168945312), FLOAT(39.44099426269531), FLOAT(309.14892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-18.505996704101562), FLOAT(41.43499755859375), FLOAT(315.4049072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-15.863998413085938), FLOAT(40.22599792480469), FLOAT(308.407958984375), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunctionFromAnotherScript("btlcom", "ShardSearchEV", [INT(6), INT(0), FLOAT(-1.0)])
    CallFunction("game_set_shard_search_chr_color", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5351), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5258), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40452), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(0), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(1), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(2), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(3), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(4), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(10), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(119), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(118), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(106), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5258), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5351), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11090), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40301), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40302), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40303), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40304), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40305), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40306), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40307), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40308), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40309), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40310), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40311), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40312), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40451), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40452), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40453), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40454), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40455), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40456), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40457), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40458), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40459), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40460), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(40301), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_E#M_2#B_0'])
    Command("SetAnimation", [INT(118), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(118), '<#E_E#M_2#B_0><K>', 'Uou! O que é tudo isso?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40301), '<#E_E#M_2#B_0><KR>', 'Olhem! Pegadas!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(-6.0), FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-18.57799530029297), FLOAT(40.404998779296875), FLOAT(301.638916015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-9.775997161865234), FLOAT(41.63899230957031), FLOAT(300.60400390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-18.636993408203125), FLOAT(39.85398864746094), FLOAT(300.3759765625), INT(15), INT(2), INT(-1)])
    Command("SetAnimation", [INT(119), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(119), '<#E_2#M_2#B[3]><K>', 'Essa é uma função de busca que os orbments táticos mais recentes', INT(10), 'podem usar...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(40451), '<#E_2#M_2#B_0><KR>', 'Mas olhando para onde essas pegadas estão indo...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-8.431999206542969), FLOAT(40.00498962402344), FLOAT(301.1119384765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-15.476997375488281), FLOAT(41.13099670410156), FLOAT(300.2979736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-8.52199935913086), FLOAT(40.31298828125), FLOAT(301.6689453125), INT(15), INT(2), INT(-1)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(106), FLOAT(1.0), FLOAT(0.7999999523162842), FLOAT(-5.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(106), '<#E_2#M_2#B[7]><KR>', 'Eles se dividiram em áreas diferentes?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0><K>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.37399673461914), FLOAT(41.105987548828125), FLOAT(317.06298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.3999996185302734), FLOAT(90.13400268554688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8909997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("game_shard_search_end", [INT(0)])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(106), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(254.54498291015625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(227.126953125), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'Não temos muito tempo. Vamos nos separar e ir atrás deles.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(118), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(119), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(118), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(106), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5258), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5351), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11090), FLOAT(0.5)])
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
    CallFunction("chr_look_reset", [INT(40311), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40312), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40451), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40452), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40453), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40454), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40455), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40456), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40457), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40458), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40459), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40460), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(119), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(118), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(106), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11090), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40303), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40304), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40305), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40307), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40308), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40309), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40311), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40312), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40451), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40453), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40454), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40455), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40456), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40457), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40458), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40459), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40460), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(106), FLOAT(0.5)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneHoldLoop', FLOAT(0.5), INT(1)])
    Command("SetAnimation", [INT(119), INT(2), 'AniEvUdegumiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Pelo que parece, as cento e poucas pessoas', INT(10), 'aqui foram em três direções diferentes.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(11), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(11), INT(106), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(256.364990234375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', 'Considerando que todos parecem estar sob o controle', INT(10), 'de alguém, é melhor imobilizá-los de alguma forma.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-15.972000122070312), FLOAT(41.09599304199219), FLOAT(317.419921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.8399996757507324), FLOAT(-77.46600341796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.908999443054199), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(118), INT(2), 'AniEvOdorokiEnd'])
    CallFunction("chr_look_chr", [INT(119), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(106), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(11), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(119), FLOAT(101.208984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_turn_to", [INT(106), FLOAT(95.35198974609375), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(119), '<#E_6#M_2#B_0>', 'Entendido. Sem objeções.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(106), '<#E[3#80w98[autoE8]]#M_2#B_0>', 'Digo o mesmo! Mas como vamos nos dividir?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-12.48699951171875), FLOAT(41.20599365234375), FLOAT(316.7769775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.239997863769531), FLOAT(38.77398681640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0949997901916504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[1#100w0[autoE0]]#M_2#B_0>', 'Com base nas pegadas, a maior parte do grupo foi para', INT(10), 'as partes do parque abertas ao público.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-8.597999572753906), FLOAT(39.58099365234375), FLOAT(281.742919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-9.99899673461914), FLOAT(40.94898986816406), FLOAT(289.116943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.757999420166016), FLOAT(40.60398864746094), FLOAT(282.3330078125), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(80.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("btlcom", "ShardSearchEV", [INT(6), INT(0), FLOAT(-1.0)])
    CallFunction("effect_stop", [INT(65535), INT(100), INT(0), FLOAT(0.0)])
    CallFunction("game_set_shard_search_chr_color", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(106), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5258), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5351), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11090), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40311), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40312), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(119), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(118), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40301), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40302), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40303), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40304), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40305), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40306), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40307), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40308), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40309), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(40310), FLOAT(-6.783998489379883), FLOAT(39.56498718261719), FLOAT(279.7889404296875), FLOAT(0.5)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><K>', 'São áreas bem amplas, então é melhor mandarmos', INT(10), 'grupos acostumados com patrulha — a polícia ou a guilda.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-15.618000030517578), FLOAT(41.11799621582031), FLOAT(317.3509521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.840000152587891), FLOAT(29.253997802734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5829997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("game_shard_search_end", [INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvPhoneHoldEnd', INT(0), INT(-1), INT(32)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-13.204998016357422), FLOAT(39.61000061035156), FLOAT(315.6719970703125), FLOAT(316.5809326171875)])
    CallFunction("chr_turn_to", [INT(106), FLOAT(167.52899169921875), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(106), '<#E[1#200w0[autoE0]]#M_2#B_0>', 'Não sou muito fã de você dar as ordens por', INT(10), 'aqui... Mas isso faz sentido.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(5258), '<#E_2#M_0#B_0>', 'Nós temos uma boa experiência patrulhando. A gente', INT(10), 'revesa uma vez por semana, afinal.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-17.763999938964844), FLOAT(41.31498718261719), FLOAT(317.407958984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.439998626708984), FLOAT(-168.78594970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.190999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-18.141998291015625), FLOAT(39.75599670410156), FLOAT(318.972900390625), FLOAT(180.0)])
    CallFunction("chr_look_reset", [INT(119), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(119), FLOAT(352.9969482421875), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(119), '<#E[1#170w2[autoE2]]#M_2#B_0>', 'Um plano sensato. Vocês estão todos com seus coletes à prova', INT(10), 'de balas, certo?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(118), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(118), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40303), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40304), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40305), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40307), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40308), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40309), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(119), FLOAT(0.5)])
    Command("SetAnimation", [INT(118), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(118), INT(2), 'AniEvGunBtlWait'])
    Command("SetAnimation", [INT(40301), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvGunArmed'])
    Command("SetAnimation", [INT(40302), INT(3), 'AniAttachEqu0212'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEv30160'])
    Command("SetAnimation", [INT(40303), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvGunArmed'])
    Command("SetAnimation", [INT(40304), INT(3), 'AniAttachEqu0212'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEv30160'])
    Command("SetAnimation", [INT(40305), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEvGunBtlWait'])
    Command("SetAnimation", [INT(40306), INT(3), 'AniAttachEqu0212'])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEv30160'])
    Command("SetAnimation", [INT(40307), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvGunBtlWait'])
    Command("SetAnimation", [INT(40308), INT(3), 'AniAttachEqu0212'])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEv30160'])
    Command("SetAnimation", [INT(40309), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(40309), INT(2), 'AniEv30040'])
    Command("SetAnimation", [INT(40310), INT(3), 'AniAttachEqu0227'])
    Command("SetAnimation", [INT(40310), INT(2), 'AniEv30040'])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', FLOAT(1.1999998092651367), INT(41052), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-17.79999542236328), FLOAT(41.08000183105469), FLOAT(318.824951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.6399993896484375), FLOAT(-30.34600067138672), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8359999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(40301), '<#E_2#M_2#B_0>', 'Sim, senhor!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40302), '<#E_2#M_2#B_0>', 'Temos tudo o que precisamos para derrubá-los!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11), INT(40452), FLOAT(0.5)])
    CallFunction("chr_face", [INT(11), '#E[1#30w0[autoE0]]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(11), FLOAT(351.3609619140625), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-14.155998229980469), FLOAT(41.089996337890625), FLOAT(317.260986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.519998550415039), FLOAT(-137.70599365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9570000171661377), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(0), INT(-15), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40303), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40304), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40305), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40307), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40308), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40309), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(11), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E[#70s10[autoE0]]#M_2#B[#70s07]>', 'Podemos deixar a área arborizada para a Heiyue?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(11), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(40461), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("camera_lookat", [FLOAT(-13.616996765136719), FLOAT(40.88800048828125), FLOAT(317.5458984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.039999008178711), FLOAT(-170.82598876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.741998672485352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', 'Parece que eles trouxeram seus "guarda-costas", afinal.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-12.87399673461914), FLOAT(41.17999267578125), FLOAT(321.2259521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.119999885559082), FLOAT(45.093994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9719996452331543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.837997436523438), FLOAT(41.17999267578125), FLOAT(321.18994140625), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(40462), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(330.5570068359375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(337.1209716796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(334.4669189453125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(332.7178955078125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(338.19091796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(330.85498046875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(23.169998168945312), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11133), FLOAT(234.0), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvSianEnd'])
    CallFunction("CHR_SHOW", [INT(40461)])
    CallFunction("CHR_SHOW", [INT(40462)])
    CallFunction("CHR_SHOW", [INT(40463)])
    CallFunction("CHR_SHOW", [INT(40464)])
    CallFunction("CHR_SHOW", [INT(40465)])
    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(5351), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11090), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40311), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40312), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_stop_turn", [INT(106)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-15.861000061035156), FLOAT(39.66499328613281), FLOAT(317.35595703125), FLOAT(51.071990966796875)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-15.062999725341797), FLOAT(39.65699768066406), FLOAT(317.60400390625), FLOAT(49.65899658203125)])
    CallFunction("chr_set_pos", [INT(5351), FLOAT(-14.898998260498047), FLOAT(39.67900085449219), FLOAT(318.5159912109375), FLOAT(75.4229736328125)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-15.652999877929688), FLOAT(39.69200134277344), FLOAT(318.5279541015625), FLOAT(55.35499572753906)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(-16.572998046875), FLOAT(39.70599365234375), FLOAT(318.409912109375), FLOAT(61.386993408203125)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(-16.019996643066406), FLOAT(39.71199035644531), FLOAT(319.2569580078125), FLOAT(71.09698486328125)])
    CallFunction("chr_look_chr", [INT(106), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11090), INT(40461), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40311), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40312), INT(40462), FLOAT(0.5)])
    CallFunction("chr_face", [INT(119), '#L_7#G[0]#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(119), INT(40462), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(40462), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41032), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(40461), FLOAT(0.75), FLOAT(1.5), INT(0)])
    CallFunction("chr_set_stealth", [INT(40462), FLOAT(0.75), FLOAT(1.5), INT(0)])
    CallFunction("chr_set_stealth", [INT(40463), FLOAT(0.75), FLOAT(1.5), INT(0)])
    CallFunction("chr_set_stealth", [INT(40464), FLOAT(0.75), FLOAT(1.5), INT(0)])
    CallFunction("chr_set_stealth", [INT(40465), FLOAT(0.75), FLOAT(1.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(-14.877998352050781), FLOAT(41.03399658203125), FLOAT(318.5399169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0), FLOAT(-132.2659912109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.788999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(11090), INT(40462), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11090), '<#L[17[autoL7]]#G[1]#M_2#B_0>', 'Mas o quê...! Quando eles...?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5351), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5351), '<#E_2#M_2#B_0>', 'Hã... Achei ter sentido algo estranho.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.14699935913086), FLOAT(41.19898986816406), FLOAT(320.52490234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-15.476997375488281), FLOAT(41.13299560546875), FLOAT(319.2359619140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.227996826171875), FLOAT(41.24198913574219), FLOAT(320.60400390625), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(40452), '<#E[1]#M_A#B_0>', 'Heh. Tenho certeza que não faço ideia do que você', INT(10), 'está falando.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40452), '<#E_2#M_A#B_0>', 'Estamos aqui a pedido da Srta. Ashen e do Mestre', INT(10), 'Cao. Por favor, deixem conosco.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(40451), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(40451), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(40451), INT(0), INT(-60), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(40451), '<#E_2#M_2#B_0>', 'O grupo de vocês vai ficar bem sem ajuda? A área', INT(10), 'final parece ter ficado selada por bastante', INT(10), 'tempo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.049999237060547), FLOAT(41.207000732421875), FLOAT(316.8819580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.8799998760223389), FLOAT(117.69400024414062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.428999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.315000057220459), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.699996948242188), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(120.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(40461)])
    CallFunction("CHR_ERASE", [INT(40462)])
    CallFunction("CHR_ERASE", [INT(40463)])
    CallFunction("CHR_ERASE", [INT(40464)])
    CallFunction("CHR_ERASE", [INT(40465)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-13.204998016357422), FLOAT(39.61000061035156), FLOAT(315.6719970703125), FLOAT(89.77099609375)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(113.85299682617188), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(115.92098999023438), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(117.96697998046875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(113.85498046875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(121.22698974609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(113.64700317382812), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(102.34100341796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(60), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(0), '<#E[3#120w2[autoE2]]#M_2#B[0#50w3]>', 'Pois é. O lugar onde dois massacres rolaram na', INT(10), 'época da revolução—antes mesmo de ter um', INT(10), 'parque aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0999999046325684), INT(30)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_stop_turn", [INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.470996856689453), FLOAT(39.64698791503906), FLOAT(316.8809814453125), FLOAT(64.03399658203125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.45199966430664), FLOAT(39.6669921875), FLOAT(317.031005859375), FLOAT(113.85299682617188)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-11.669998168945312), FLOAT(41.144989013671875), FLOAT(318.8609619140625), FLOAT(126.37399291992188)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-11.073997497558594), FLOAT(39.70599365234375), FLOAT(318.708984375), FLOAT(120.16000366210938)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    Command("SetAnimation", [INT(1), INT(3), 'AniAttachEqu0301'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv40505', INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'LeftArm', FLOAT(25.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'RightArm', FLOAT(25.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'LeftForeArm', FLOAT(-35.0), FLOAT(-5.0), FLOAT(-2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'RightForeArm', FLOAT(-35.0), FLOAT(10.0), FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'LeftElbowRoll', FLOAT(-17.5), FLOAT(0.0), FLOAT(-2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'RightElbowRoll', FLOAT(-17.5), FLOAT(0.0), FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Ah. Um deles foi quando o Exército Imperial disparou', INT(10), 'uma barragem nas forças revolucionárias, não foi?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0999999046325684), INT(30)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'E o outro foi durante o reinado de terror de Auguste...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-11.354999542236328), FLOAT(41.05198669433594), FLOAT(316.9859619140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.4799998998641968), FLOAT(14.733997344970703), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7559998035430908), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(1), '<#E[3]#M_2#B_0>', 'A área foi selada desde então como um sítio', INT(10), 'histórico para honrar os mortos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(1), INT(-21), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(0.0), INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.333000183105469), FLOAT(41.01499938964844), FLOAT(316.9840087890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-10.944000244140625), FLOAT(40.7659912109375), FLOAT(316.1448974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.234996795654297), FLOAT(40.95599365234375), FLOAT(317.02294921875), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(1), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'RightHand_Point', INT(3)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-10.518997192382812), FLOAT(39.67698669433594), FLOAT(316.656982421875), FLOAT(296.0469970703125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-9.981998443603516), FLOAT(39.70799255371094), FLOAT(317.7550048828125), FLOAT(222.5159912109375)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-11.11199951171875), FLOAT(40.91400146484375), FLOAT(316.8900146484375), FLOAT(0.5)])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-10.666999816894531), FLOAT(40.98500061035156), FLOAT(317.04296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.862998962402344), FLOAT(60.91499328613281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.934999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-17.696998596191406), FLOAT(39.71598815917969), FLOAT(317.3948974609375), FLOAT(99.15298461914062)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-18.36199951171875), FLOAT(39.74699401855469), FLOAT(318.096923828125), FLOAT(138.94000244140625)])
    CallFunction("chr_face", [INT(119), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(118), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(119), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(118), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(106), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11090), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(40451), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40303), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40304), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40305), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40307), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40308), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40309), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40311), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40312), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40451), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40453), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40454), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40455), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40456), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40457), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40458), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40459), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40460), INT(1), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[1]#M_2#B_0>', 'Tá brilhando de novo... Quer que a gente vá por ali?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvYaruki'])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_0#B_0>', 'Hah! Acho que sabemos quem tá nos esperando lá.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-17.75299835205078), FLOAT(41.26499938964844), FLOAT(317.5989990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.416999816894531), FLOAT(-65.48397827148438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3299999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(3), 'AniDetachEqu0301'])
    Command("SetAnimation", [INT(1), INT(2), 'AniWait'])
    CallFunction("chr_set_joint_rot", [INT(1), 'LeftArm', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'RightArm', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'LeftForeArm', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'RightForeArm', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'LeftElbowRoll', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(1), 'RightElbowRoll', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(118), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_8#M_2#B_0'])
    CallFunction("EMO_HATENA", [INT(118), INT(0), FLOAT(-0.09999999403953552), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(118), '<#E_8#M_2#B_0>', 'Hã? Do que você tá falando?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(119), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(119), '<#E[1#100w2[autoE2]]#M_2#B_0>', 'Não importa agora. Mas têm certeza que vão', INT(10), 'ficar bem só com esse punhado de gente?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-13.979999542236328), FLOAT(40.959991455078125), FLOAT(317.3359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6569995880126953), FLOAT(79.875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4509992599487305), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.963996887207031), FLOAT(40.95500183105469), FLOAT(317.2449951171875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvYarukiEnd'])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(118), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(106), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11090), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40303), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40304), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40305), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40307), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40308), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40309), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40311), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40312), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40451), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40453), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40454), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40455), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40456), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40457), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40458), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40459), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40460), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(119), FLOAT(0.5)])
    Command("SetAnimation", [INT(106), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(106), '<#E_8#M_2#B_0><KR>', 'É... Mesmo com a Elaine e o Sr. Zeman com vocês,', INT(10), 'estamos lidando com muita gente aqui.'])
    CallFunction("chr_turn_to", [INT(0), FLOAT(284.7379150390625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(263.3319091796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(298.928955078125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(274.6209716796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(243.81396484375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(227.322998046875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(222.06500244140625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40452), '<#E_0#M_2#B_0><KR>', "Se precisarem, talvez alguns dos nossos 'assistentes'", INT(10), 'possam dar uma mãozinha.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("sound_play_se", [INT(42171), FLOAT(-10.0), INT(2), FLOAT(0.0), FLOAT(0.9499998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("CHR_SHOW", [INT(19)])
    CallFunction("CHR_SHOW", [INT(62)])
    CallFunction("CHR_SHOW", [INT(40571)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(62), '#L[0[autoL0]]#l[0[autol0]]#G[1]#g[1]#M_2#B_0'])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(19), 'Voz de Mulher'])
    Command("Cmd_text_06", [INT(19), '<#L[0[autoL0]]#l[0[autol0]]#G[1]#g[1]#M_0#B_0>', INT(11), INT(33926), 'Não vai ter necessidade disso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(19), ''])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(313.4249267578125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(0), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(1), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(2), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(119), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(118), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(106), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5258), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5351), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11090), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40301), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40302), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40303), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40304), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40305), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40306), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40307), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40308), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40309), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40310), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40311), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40312), INT(19), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40451), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40452), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40453), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40454), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40455), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40456), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40457), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40458), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40459), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(40460), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(119), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(118), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(106), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11090), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5351), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40311), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40312), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40452), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(106), INT(2), 'AniEvSianEnd'])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), FLOAT(-0.09999999403953552), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), FLOAT(-0.09999999403953552), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), FLOAT(-0.09999999403953552), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_move_to", [INT(40571), FLOAT(-9.187000274658203), FLOAT(39.839996337890625), FLOAT(323.865966796875), FLOAT(4.5), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40571), INT(0), INT(2)])
    CallFunction("chr_play_animeclip", [INT(40571), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.61199951171875), FLOAT(40.68798828125), FLOAT(330.79296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.20199966430664), FLOAT(40.6719970703125), FLOAT(328.6279296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.298999786376953), FLOAT(40.864990234375), FLOAT(330.8319091796875), INT(3), INT(2), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42171), FLOAT(-4.0), INT(2)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunction("chr_set_flag", [INT(40571), INT(16)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.45199966430664), FLOAT(39.66400146484375), FLOAT(317.031005859375), FLOAT(346.053955078125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-11.907997131347656), FLOAT(39.68299865722656), FLOAT(318.3629150390625), FLOAT(352.06396484375)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(358.3829345703125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(350.305908203125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(349.1510009765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(359.7509765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(7.805999755859375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-11.669998168945312), FLOAT(41.144989013671875), FLOAT(318.8609619140625), FLOAT(11.14999771118164)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-11.073997497558594), FLOAT(39.70599365234375), FLOAT(318.708984375), FLOAT(358.9189453125)])
    Command("SetAnimation", [INT(5351), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_face", [INT(40451), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-14.692996978759766), FLOAT(39.71199035644531), FLOAT(320.364013671875), FLOAT(16.54199981689453)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-13.763999938964844), FLOAT(39.71299743652344), FLOAT(320.6199951171875), FLOAT(15.740997314453125)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-15.902999877929688), FLOAT(39.73500061035156), FLOAT(320.8179931640625), FLOAT(15.542999267578125)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-14.93899917602539), FLOAT(39.739990234375), FLOAT(322.3499755859375), FLOAT(25.60399627685547)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-14.14699935913086), FLOAT(39.730987548828125), FLOAT(321.595947265625), FLOAT(16.90399932861328)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-15.150997161865234), FLOAT(39.733001708984375), FLOAT(321.3209228515625), FLOAT(16.90399932861328)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-16.011993408203125), FLOAT(39.75799560546875), FLOAT(322.8079833984375), FLOAT(16.90399932861328)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-15.84000015258789), FLOAT(39.74598693847656), FLOAT(321.742919921875), FLOAT(16.90399932861328)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-14.093997955322266), FLOAT(39.735992431640625), FLOAT(322.7569580078125), FLOAT(4.489999771118164)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-13.13699722290039), FLOAT(39.733001708984375), FLOAT(322.5189208984375), FLOAT(16.90399932861328)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-18.36199951171875), FLOAT(39.74699401855469), FLOAT(318.096923828125), FLOAT(39.47999572753906)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-17.696998596191406), FLOAT(39.71598815917969), FLOAT(317.3948974609375), FLOAT(17.287994384765625)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-17.258995056152344), FLOAT(39.72099304199219), FLOAT(318.23193359375), FLOAT(30.249000549316406)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-18.141998291015625), FLOAT(39.75599670410156), FLOAT(318.972900390625), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-20.086997985839844), FLOAT(39.80400085449219), FLOAT(318.8489990234375), FLOAT(60.23799133300781)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-18.849998474121094), FLOAT(39.80499267578125), FLOAT(321.0439453125), FLOAT(76.927001953125)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-18.18000030517578), FLOAT(39.77398681640625), FLOAT(320.10791015625), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-19.180999755859375), FLOAT(39.77398681640625), FLOAT(318.447998046875), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-19.196998596191406), FLOAT(39.7919921875), FLOAT(319.5830078125), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-17.499000549316406), FLOAT(39.766998291015625), FLOAT(320.742919921875), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-17.008995056152344), FLOAT(39.73799133300781), FLOAT(319.5279541015625), FLOAT(23.89899444580078)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-19.759994506835938), FLOAT(39.822998046875), FLOAT(320.658935546875), FLOAT(58.6199951171875)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41349), FLOAT(-10.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42171), INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.599998474121094), FLOAT(41.03099060058594), FLOAT(318.3739013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.776998519897461), FLOAT(146.7149658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9239997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(10), '<#E_E#M_2#B_0>', INT(11), INT(33927), 'Rixia!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_E#M_2#B_0>', INT(11), INT(33928), 'E a Renne também?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-16.04999542236328), FLOAT(41.06199645996094), FLOAT(319.365966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.576999664306641), FLOAT(-131.88397216796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9659996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(118), INT(62), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(118), '<#E_E#M_2#B_0>', INT(11), INT(33929), 'Hã? Não é aquela dançarina de Crossbell que vimos', INT(10), 'naquela festa...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40451), '<#E_2#M_A#B_0>', INT(11), INT(33930), 'Ah! Achei que ela já tinha saído da capital com a Srta.', INT(10), 'Ashen.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_detach_chr", [INT(40571), INT(19)])
    CallFunction("chr_detach_chr", [INT(40571), INT(62)])
    CallFunction("chr_play_animeclip", [INT(40571), 'wait', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.812999725341797), FLOAT(39.6510009765625), FLOAT(317.31591796875), FLOAT(10.229000091552734)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.817996978759766), FLOAT(39.70799255371094), FLOAT(319.6549072265625), FLOAT(18.84099578857422)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-11.786998748779297), FLOAT(39.6510009765625), FLOAT(316.501953125), FLOAT(13.166000366210938)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-10.083000183105469), FLOAT(39.72599792480469), FLOAT(319.2269287109375), FLOAT(336.430908203125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-10.518997192382812), FLOAT(39.67698669433594), FLOAT(316.656982421875), FLOAT(347.06689453125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-11.463996887207031), FLOAT(39.65599060058594), FLOAT(316.470947265625), FLOAT(5.554998397827148)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-10.352996826171875), FLOAT(39.774993896484375), FLOAT(322.9869384765625), FLOAT(209.15899658203125)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-10.435997009277344), FLOAT(39.78498840332031), FLOAT(323.7689208984375), FLOAT(214.56097412109375)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-14.195999145507812), FLOAT(39.67399597167969), FLOAT(318.7908935546875), FLOAT(51.071990966796875)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-15.338996887207031), FLOAT(39.72599792480469), FLOAT(320.5369873046875), FLOAT(74.18399047851562)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-14.562000274658203), FLOAT(39.71099853515625), FLOAT(320.242919921875), FLOAT(69.614990234375)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-14.541999816894531), FLOAT(39.66099548339844), FLOAT(318.0439453125), FLOAT(49.65899658203125)])
    CallFunction("chr_set_pos", [INT(5351), FLOAT(-14.427997589111328), FLOAT(39.694000244140625), FLOAT(319.4599609375), FLOAT(58.46099853515625)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-15.180999755859375), FLOAT(39.67999267578125), FLOAT(318.4329833984375), FLOAT(55.35499572753906)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-17.319000244140625), FLOAT(39.72898864746094), FLOAT(318.5570068359375), FLOAT(59.58099365234375)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-18.141998291015625), FLOAT(39.75599670410156), FLOAT(318.972900390625), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-19.922996520996094), FLOAT(39.80400085449219), FLOAT(319.093994140625), FLOAT(70.06097412109375)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-18.644996643066406), FLOAT(39.800994873046875), FLOAT(321.0919189453125), FLOAT(76.927001953125)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-17.656997680664062), FLOAT(39.75898742675781), FLOAT(319.9678955078125), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-19.180999755859375), FLOAT(39.77398681640625), FLOAT(318.447998046875), FLOAT(91.1669921875)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-18.932998657226562), FLOAT(39.79100036621094), FLOAT(319.98193359375), FLOAT(76.26199340820312)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-17.3489990234375), FLOAT(39.761993408203125), FLOAT(320.6319580078125), FLOAT(63.01499938964844)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-16.670997619628906), FLOAT(39.72898864746094), FLOAT(319.458984375), FLOAT(61.5)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-19.759994506835938), FLOAT(39.822998046875), FLOAT(320.658935546875), FLOAT(58.6199951171875)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(-16.100997924804688), FLOAT(39.694000244140625), FLOAT(318.31494140625), FLOAT(61.386993408203125)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(-15.54800033569336), FLOAT(39.70399475097656), FLOAT(319.1619873046875), FLOAT(71.09698486328125)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-14.905998229980469), FLOAT(39.735992431640625), FLOAT(321.7999267578125), FLOAT(75.23397827148438)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-14.351997375488281), FLOAT(39.73199462890625), FLOAT(321.4580078125), FLOAT(74.4329833984375)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-16.458999633789062), FLOAT(39.75498962402344), FLOAT(321.7869873046875), FLOAT(71.9019775390625)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-15.477996826171875), FLOAT(39.75498962402344), FLOAT(323.2669677734375), FLOAT(81.96298217773438)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-14.685997009277344), FLOAT(39.739990234375), FLOAT(322.512939453125), FLOAT(73.26300048828125)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-15.627998352050781), FLOAT(39.74699401855469), FLOAT(322.032958984375), FLOAT(73.26300048828125)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-16.550994873046875), FLOAT(39.77899169921875), FLOAT(323.7249755859375), FLOAT(73.26300048828125)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-16.378997802734375), FLOAT(39.76399230957031), FLOAT(322.659912109375), FLOAT(73.26300048828125)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-14.868999481201172), FLOAT(39.753997802734375), FLOAT(323.9599609375), FLOAT(91.677978515625)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-14.187000274658203), FLOAT(39.739990234375), FLOAT(323.199951171875), FLOAT(73.26300048828125)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-14.659000396728516), FLOAT(39.66899108886719), FLOAT(318.284912109375), FLOAT(49.65899658203125)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-15.312999725341797), FLOAT(39.68699645996094), FLOAT(318.5880126953125), FLOAT(55.35499572753906)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(-16.232994079589844), FLOAT(39.69898986816406), FLOAT(318.469970703125), FLOAT(61.386993408203125)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(-15.680000305175781), FLOAT(39.70799255371094), FLOAT(319.31689453125), FLOAT(71.09698486328125)])
    CallFunction("chr_set_pos", [INT(40571), FLOAT(-9.187000274658203), FLOAT(39.839996337890625), FLOAT(323.865966796875), FLOAT(163.24798583984375)])
    CallFunction("chr_look_chr", [INT(19), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(10), INT(0)])
    CallFunction("chr_face", [INT(62), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5351), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11090), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40311), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40312), '#E_2#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-11.057998657226562), FLOAT(39.74598693847656), FLOAT(321.7239990234375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(-11.441997528076172), FLOAT(39.74699401855469), FLOAT(322.408935546875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_94"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(19), LoadResult(0)])

    Label("Loc_94")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_95"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62), LoadResult(0)])

    Label("Loc_95")

    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.147998809814453), FLOAT(40.98199462890625), FLOAT(321.7569580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.196998596191406), FLOAT(40.865997314453125), FLOAT(320.761962890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.064998626708984), FLOAT(41.0989990234375), FLOAT(321.6610107421875), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("SOUND_PLAY_BGM", [INT(2423), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_0#B_0>', INT(11), INT(33931), 'Recebi uma ligação do Bermotti, então vim me juntar', INT(10), 'à diversão.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E[4]#e[5]#M_0#B_0>', INT(11), INT(33932), 'Se a Soluções Arkride precisar de uma mão, estou', INT(10), 'mais do que disposta a emprestar a minha.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_wait_move", [INT(19)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-10.989997863769531), FLOAT(40.99699401855469), FLOAT(319.636962890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.8359999656677246), FLOAT(162.822998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.187999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    Command("Cmd_text_06", [INT(1), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(33933), 'Com certeza precisamos! Muito obrigada mesmo!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_0#B_0>', INT(11), INT(33934), 'Ter você junto vale por mais umas cem pessoas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-11.34499740600586), FLOAT(41.14399719238281), FLOAT(322.4359130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.156000137329102), FLOAT(83.54299926757812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9900000095367432), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_A#B_0>', INT(11), INT(33935), 'A Ashen pediu pra eu ficar e cuidar de qualquer', INT(10), 'assunto pendente aqui em Edith, então vim', INT(10), 'ajudar também.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(62), '#E[3]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(62), INT(40451), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(62), '<#E_2#M_2#B_0>', INT(11), INT(33936), 'Eu irei ajudar vocês, membros das famílias Lu e', INT(10), 'Lee.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-14.275997161865234), FLOAT(41.08399963378906), FLOAT(321.5050048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.36399996280670166), FLOAT(-113.49697875976562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.928999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(40451), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(40451), '<#E[33333332[autoE2]]#M_2#B_0>', INT(11), INT(33937), 'É uma honra... Mas, tem certeza?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvTeukase'])
    Command("Cmd_text_06", [INT(40452), '<#E_0#M_2#B_0>', INT(11), INT(33938), 'Considerando os números deles, não seria melhor', INT(10), 'você se juntar ao grupo do fixer?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-11.345996856689453), FLOAT(41.144989013671875), FLOAT(322.43798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8439998626708984), FLOAT(105.14297485351562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8420000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(119), '#E_0#M_2#B_0'])
    CallFunction("CHR_HEAD_NO", [INT(62), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvTemuneEnd'])
    Command("Cmd_text_06", [INT(62), '<#E[3]#M_2#B_0>', INT(11), INT(33939), 'Não. Dada a situação, acho que precisaremos nos', INT(10), 'preparar para mais do que apenas uma ameaça.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(62), INT(119), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(62), '<#E_2#M_2#B_0>', INT(11), INT(33940), 'Membros da polícia e da guilda, por favor, cuidado.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-14.031997680664062), FLOAT(41.2139892578125), FLOAT(319.4169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.282999038696289), FLOAT(156.86297607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0229997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvTeukaseEnd'])
    Command("Cmd_text_06", [INT(119), '<#E_2#M_2#B_0>', INT(11), INT(33941), 'Entendido. Chamamos reforços, e eles serão', INT(10), 'enviados a todas as áreas assim que chegarem.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(119), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(119), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(119), '<#E_2#M_2#B_0>', INT(11), INT(33942), 'Arkride, tomem cuidado vocês aí!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-12.819999694824219), FLOAT(41.20599365234375), FLOAT(317.4449462890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.203998565673828), FLOAT(-114.8179931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0639996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(11), '#E_2#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(119), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E[#70s32[autoE2]]#M_0#B_0>', INT(11), INT(33943), 'É, vocês todos também. Certo, então. Bora mexer!'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(0), '#E[#70s32[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(1), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(11), '#E[3]#M_2#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(11), FLOAT(1.1999998092651367), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_look_chr", [INT(11), INT(40311), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(326.2569580078125), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(-13.9739990234375), FLOAT(40.886993408203125), FLOAT(317.637939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.555999755859375), FLOAT(-53.45799255371094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.23799991607666), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.902000427246094), FLOAT(40.886993408203125), FLOAT(317.7359619140625), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(0)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', INT(11), INT(33944), 'Daqui em diante, a polícia, guilda, Heiyue e a Soluções', INT(10), 'Arkride começarão sua missão conjunta.'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40308), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40309), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40310), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40311), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40312), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40451), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40452), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40453), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40454), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40455), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40456), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40457), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40458), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40459), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40460), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(106), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5351), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11090), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(119), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(118), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40301), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40302), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40303), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40304), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40305), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40307), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40308), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40309), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40310), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40311), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40312), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40451), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40452), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40453), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40454), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40455), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40456), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40457), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40458), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40459), INT(11), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40460), INT(11), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(14.324996948242188), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(231.16400146484375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(277.0819091796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(261.1219482421875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(259.5679931640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(244.9749755859375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(284.947998046875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(228.91796875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(106), FLOAT(135.510986328125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(119), FLOAT(154.053955078125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(5258), FLOAT(134.09796142578125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(5351), FLOAT(142.89996337890625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(11090), FLOAT(139.79400634765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40311), FLOAT(120.88299560546875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40312), FLOAT(140.24200439453125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40451), FLOAT(165.364990234375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40452), FLOAT(164.56298828125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40453), FLOAT(162.031982421875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40454), FLOAT(172.09295654296875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40455), FLOAT(175.594970703125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40456), FLOAT(163.39300537109375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40457), FLOAT(163.39300537109375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40458), FLOAT(163.39300537109375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40459), FLOAT(181.8079833984375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    CallFunction("chr_turn_to", [INT(40460), FLOAT(175.26995849609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-14.000999450683594), FLOAT(41.10198974609375), FLOAT(317.2919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.403999328613281), FLOAT(176.10198974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9829998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1059999465942383), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.812999725341797), FLOAT(39.64898681640625), FLOAT(317.31591796875), FLOAT(307.1319580078125)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-15.338996887207031), FLOAT(39.72599792480469), FLOAT(320.5369873046875), FLOAT(154.553955078125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-11.669998168945312), FLOAT(41.144989013671875), FLOAT(318.8609619140625), FLOAT(235.81298828125)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-10.750999450683594), FLOAT(39.70500183105469), FLOAT(318.3330078125), FLOAT(259.260986328125)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-17.319000244140625), FLOAT(39.72898864746094), FLOAT(318.5570068359375), FLOAT(113.1929931640625)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-18.141998291015625), FLOAT(39.75599670410156), FLOAT(318.972900390625), FLOAT(112.23199462890625)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-19.922996520996094), FLOAT(39.80400085449219), FLOAT(319.093994140625), FLOAT(105.32498168945312)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-18.644996643066406), FLOAT(39.800994873046875), FLOAT(321.0919189453125), FLOAT(130.53900146484375)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-17.656997680664062), FLOAT(39.75898742675781), FLOAT(319.9678955078125), FLOAT(112.23199462890625)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-19.180999755859375), FLOAT(39.77398681640625), FLOAT(318.447998046875), FLOAT(95.9749755859375)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-18.932998657226562), FLOAT(39.79100036621094), FLOAT(319.98193359375), FLOAT(129.87396240234375)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-17.3489990234375), FLOAT(39.761993408203125), FLOAT(320.6319580078125), FLOAT(116.62698364257812)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-16.670997619628906), FLOAT(39.72898864746094), FLOAT(319.458984375), FLOAT(115.11199951171875)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-19.759994506835938), FLOAT(39.822998046875), FLOAT(320.658935546875), FLOAT(112.23199462890625)])
    CallFunction("chr_look_chr", [INT(0), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(119), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), INT(119), FLOAT(0.5)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(119), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#L[1#200w0[autoL0]]#G[1#200w3]#M_2#B_0>', INT(11), INT(33945), 'Pessoal, compartilhem os códigos de comunicação. Se', INT(10), 'algo rolar, contatem os outros imediatamente!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_display_name", [INT(40301), 'Todos'])
    Command("Cmd_text_06", [INT(40301), '<#E_2#M_2#B_0>', INT(11), INT(34301), '<S6>Certo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-16.519996643066406), FLOAT(40.834991455078125), FLOAT(318.118896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.891998291015625), FLOAT(40.12199401855469), FLOAT(318.6959228515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-17.04199981689453), FLOAT(40.4119873046875), FLOAT(316.053955078125), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(11), INT(106), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(65535), INT(241), 'EV_02C_16_00_PEOPLE_RUN'])
    CallFunction("sound_play_se", [INT(42001), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_stop_se", [INT(42001), FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.906997680664062), FLOAT(40.9739990234375), FLOAT(320.9779052734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4130001068115234), FLOAT(31.784996032714844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4509992599487305), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(10), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(10), INT(62), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(333.5989990234375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_2#B_0>', INT(11), INT(33946), 'Eu sei que não preciso me preocupar contigo, Rixia,', INT(10), 'mas ainda assim, cuidado. Entendeu?'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(62), INT(10), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-11.298999786376953), FLOAT(41.108001708984375), FLOAT(322.4239501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.719999313354492), FLOAT(77.31500244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3249998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_flag", [INT(62), INT(16)])
    CallFunction("chr_look_chr", [INT(0), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(1), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(2), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(62), FLOAT(1.1999998092651367), FLOAT(0.7999999523162842), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(62), '<#E[33333332[autoE2]]#M_A#B_0>', INT(11), INT(33947), 'Sim, você também! Por favor, vá e dê um fim no que', INT(10), 'quer que ele esteja tramando!'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_face", [INT(62), '#E[#70s32[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(62), '#E[#60s3]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(62), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(62), FLOAT(-31.660995483398438), FLOAT(40.21299743652344), FLOAT(307.972900390625), multiply(FLOAT(4.0), FLOAT(1.0999999046325684)), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(62), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41045), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_stop_move", [INT(62), INT(0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-15.312000274658203), FLOAT(39.70899963378906), FLOAT(319.6639404296875), FLOAT(233.83197021484375)])
    CallFunction("chr_change_skin", [INT(62), 'chr5113', INT(0)])
    Command("SetAnimation", [INT(62), INT(3), 'AniAttachEQU0329Megane'])
    Command("SetAnimation", [INT(62), INT(3), 'AniAttachWeapon'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvBtlDash', INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-17.207000732421875), FLOAT(40.26399230957031), FLOAT(318.0419921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.238998413085938), FLOAT(40.0260009765625), FLOAT(315.5489501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-16.940994262695312), FLOAT(40.90599060058594), FLOAT(317.222900390625), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(274.762939453125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_move_to", [INT(62), FLOAT(-34.233001708984375), FLOAT(40.28199768066406), FLOAT(305.825927734375), multiply(FLOAT(4.0), FLOAT(1.299999713897705)), INT(0), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(62), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_stop_move", [INT(106), INT(0)])
    CallFunction("chr_stop_move", [INT(118), INT(0)])
    CallFunction("chr_stop_move", [INT(119), INT(0)])
    CallFunction("chr_stop_move", [INT(5258), INT(0)])
    CallFunction("chr_stop_move", [INT(5351), INT(0)])
    CallFunction("chr_stop_move", [INT(11090), INT(0)])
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
    CallFunction("chr_stop_move", [INT(40311), INT(0)])
    CallFunction("chr_stop_move", [INT(40312), INT(0)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-13.58199691772461), FLOAT(39.365997314453125), FLOAT(293.5299072265625), FLOAT(173.98095703125)])
    CallFunction("chr_set_pos", [INT(118), FLOAT(-18.188995361328125), FLOAT(39.53099060058594), FLOAT(303.43896484375), FLOAT(166.11895751953125)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-17.165000915527344), FLOAT(39.51499938964844), FLOAT(303.5570068359375), FLOAT(166.20794677734375)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-12.458000183105469), FLOAT(39.34098815917969), FLOAT(289.0999755859375), FLOAT(164.51397705078125)])
    CallFunction("chr_set_pos", [INT(5351), FLOAT(-13.865997314453125), FLOAT(39.35699462890625), FLOAT(292.3900146484375), FLOAT(163.8089599609375)])
    CallFunction("chr_set_pos", [INT(11090), FLOAT(-13.616996765136719), FLOAT(39.339996337890625), FLOAT(289.635009765625), FLOAT(164.1669921875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-14.944999694824219), FLOAT(39.391998291015625), FLOAT(294.6429443359375), FLOAT(164.82000732421875)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-15.176998138427734), FLOAT(39.41600036621094), FLOAT(296.1539306640625), FLOAT(164.99395751953125)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-17.1719970703125), FLOAT(39.464996337890625), FLOAT(296.284912109375), FLOAT(164.65899658203125)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-17.584999084472656), FLOAT(39.51300048828125), FLOAT(301.8289794921875), FLOAT(163.37799072265625)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-16.11699676513672), FLOAT(39.464996337890625), FLOAT(298.4359130859375), FLOAT(163.928955078125)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-16.495994567871094), FLOAT(39.477996826171875), FLOAT(297.1009521484375), FLOAT(165.281005859375)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-17.208999633789062), FLOAT(39.50299072265625), FLOAT(299.1749267578125), FLOAT(163.93096923828125)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(-16.249000549316406), FLOAT(39.47898864746094), FLOAT(300.6649169921875), FLOAT(163.42596435546875)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(-14.854999542236328), FLOAT(39.42999267578125), FLOAT(297.6209716796875), FLOAT(163.7469482421875)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(-18.441993713378906), FLOAT(39.529998779296875), FLOAT(300.19091796875), FLOAT(163.60498046875)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(-14.220996856689453), FLOAT(39.345001220703125), FLOAT(290.159912109375), FLOAT(164.2049560546875)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(-14.625), FLOAT(39.358001708984375), FLOAT(291.8779296875), FLOAT(163.99896240234375)])
    CallFunction("chr_move_to", [INT(106), FLOAT(-5.977998733520508), FLOAT(39.87599182128906), FLOAT(266.0849609375), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_move_to", [INT(118), FLOAT(-11.71500015258789), FLOAT(39.506988525390625), FLOAT(279.4320068359375), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(119), FLOAT(-9.560997009277344), FLOAT(39.498992919921875), FLOAT(276.1119384765625), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_move_to", [INT(5258), FLOAT(-4.854000091552734), FLOAT(39.894989013671875), FLOAT(261.6549072265625), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_move_to", [INT(5351), FLOAT(-6.261999130249023), FLOAT(39.92799377441406), FLOAT(264.9449462890625), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_move_to", [INT(11090), FLOAT(-6.012998580932617), FLOAT(39.904998779296875), FLOAT(262.18896484375), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-7.340999603271484), FLOAT(39.875), FLOAT(267.197998046875), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-7.572999954223633), FLOAT(39.81298828125), FLOAT(268.708984375), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-9.567996978759766), FLOAT(39.89399719238281), FLOAT(268.8389892578125), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-9.980998992919922), FLOAT(39.58099365234375), FLOAT(274.3839111328125), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40305), FLOAT(-8.512996673583984), FLOAT(39.739990234375), FLOAT(270.989990234375), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40306), FLOAT(-8.891998291015625), FLOAT(39.819000244140625), FLOAT(269.656005859375), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40307), FLOAT(-9.604999542236328), FLOAT(39.73399353027344), FLOAT(271.72900390625), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40308), FLOAT(-8.645000457763672), FLOAT(39.62998962402344), FLOAT(273.219970703125), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40309), FLOAT(-7.250999450683594), FLOAT(39.735992431640625), FLOAT(270.1759033203125), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40310), FLOAT(-10.837997436523438), FLOAT(39.69499206542969), FLOAT(272.7459716796875), FLOAT(4.0), INT(0), INT(4194304)])
    CallFunction("chr_move_to", [INT(40311), FLOAT(-6.616998672485352), FLOAT(39.944000244140625), FLOAT(262.7139892578125), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_move_to", [INT(40312), FLOAT(-7.020999908447266), FLOAT(39.94898986816406), FLOAT(264.4320068359375), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_96"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(106), LoadResult(0)])

    Label("Loc_96")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_97"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(119), LoadResult(0)])

    Label("Loc_97")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_98"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5258), LoadResult(0)])

    Label("Loc_98")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_99"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5351), LoadResult(0)])

    Label("Loc_99")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_100"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11090), LoadResult(0)])

    Label("Loc_100")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_101"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40311), LoadResult(0)])

    Label("Loc_101")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_102"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40312), LoadResult(0)])

    Label("Loc_102")

    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-16.07799530029297), FLOAT(40.345001220703125), FLOAT(301.180908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-32.63099670410156), FLOAT(41.24800109863281), FLOAT(308.56494140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-16.336997985839844), FLOAT(40.326995849609375), FLOAT(300.6239013671875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.812999725341797), FLOAT(39.64698791503906), FLOAT(317.31591796875), FLOAT(142.4239501953125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-11.817996978759766), FLOAT(39.70899963378906), FLOAT(319.6549072265625), FLOAT(142.89495849609375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-10.518997192382812), FLOAT(39.675994873046875), FLOAT(316.656982421875), FLOAT(146.00799560546875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-9.73699951171875), FLOAT(39.70599365234375), FLOAT(317.700927734375), FLOAT(143.9739990234375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-11.907997131347656), FLOAT(39.683990478515625), FLOAT(318.3629150390625), FLOAT(185.99395751953125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-10.083000183105469), FLOAT(39.727996826171875), FLOAT(319.2269287109375), FLOAT(168.60400390625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-11.463996887207031), FLOAT(39.65899658203125), FLOAT(316.470947265625), FLOAT(140.58294677734375)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-13.048999786376953), FLOAT(39.68299865722656), FLOAT(318.8109130859375), FLOAT(141.58099365234375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.96500015258789), FLOAT(39.63800048828125), FLOAT(317.2689208984375), FLOAT(141.3399658203125)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-11.051998138427734), FLOAT(39.74598693847656), FLOAT(321.7269287109375), FLOAT(135.59100341796875)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-11.669998168945312), FLOAT(41.144989013671875), FLOAT(318.8609619140625), FLOAT(162.23895263671875)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-10.79800033569336), FLOAT(39.70500183105469), FLOAT(318.4039306640625), FLOAT(168.05999755859375)])
    CallFunction("chr_stop_move", [INT(118), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(118), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(118), '#L_0#G[2]#M_2#B_0'])
    Command("SetAnimation", [INT(118), INT(2), 'AniEvGunBtlWait', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(118), INT(3), INT(0)])
    CallFunction("chr_turn_to", [INT(118), FLOAT(213.60198974609375), FLOAT(120.0), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(118), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("EMO_BIKHATE", [INT(118), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(119), '#E_2#M_2#B_0'])
    CallFunction("chr_stop_move", [INT(119), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(119), INT(118), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(119), FLOAT(274.6400146484375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(118), '<#L_7#G[7]#M_6#B_0#S_1>', INT(11), INT(33948), 'O... O quê?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(119), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(33949), 'Qual é! Esquece isso e anda logo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.071998596191406), FLOAT(40.53399658203125), FLOAT(314.5489501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.819999694824219), FLOAT(-35.12599182128906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.494998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.96099853515625), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(65), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(52.73699951171875), FLOAT(41.43998718261719), FLOAT(281.5709228515625), FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(2)])
    CallFunction("chr_curve_add", [INT(2), FLOAT(-7.602998733520508), FLOAT(39.67999267578125), FLOAT(314.52099609375)])
    CallFunction("chr_curve_add", [INT(2), FLOAT(22.207000732421875), FLOAT(40.00599670410156), FLOAT(304.001953125)])
    CallFunction("chr_curve_to", [INT(2), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.01499999687075615)])
    CallFunction("chr_curve_reset", [INT(3)])
    CallFunction("chr_curve_add", [INT(3), FLOAT(-7.331998825073242), FLOAT(39.70399475097656), FLOAT(315.5439453125)])
    CallFunction("chr_curve_add", [INT(3), FLOAT(22.477996826171875), FLOAT(39.98899841308594), FLOAT(305.02490234375)])
    CallFunction("chr_curve_to", [INT(3), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.02499999850988388)])
    CallFunction("chr_curve_reset", [INT(6)])
    CallFunction("chr_curve_add", [INT(6), FLOAT(-8.356998443603516), FLOAT(39.65998840332031), FLOAT(313.9949951171875)])
    CallFunction("chr_curve_add", [INT(6), FLOAT(21.45299530029297), FLOAT(40.045989990234375), FLOAT(303.4759521484375)])
    CallFunction("chr_curve_to", [INT(6), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.02499999850988388)])
    CallFunction("chr_curve_reset", [INT(11)])
    CallFunction("chr_curve_add", [INT(11), FLOAT(-9.419998168945312), FLOAT(39.644989013671875), FLOAT(314.1448974609375)])
    CallFunction("chr_curve_add", [INT(11), FLOAT(20.4949951171875), FLOAT(40.00299072265625), FLOAT(304.180908203125)])
    CallFunction("chr_curve_to", [INT(11), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.02499999850988388)])
    CallFunction("chr_curve_reset", [INT(5)])
    CallFunction("chr_curve_add", [INT(5), FLOAT(-8.060997009277344), FLOAT(39.70298767089844), FLOAT(316.0009765625)])
    CallFunction("chr_curve_add", [INT(5), FLOAT(21.85399627685547), FLOAT(39.99800109863281), FLOAT(306.0369873046875)])
    CallFunction("chr_curve_to", [INT(5), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_curve_reset", [INT(0)])
    CallFunction("chr_curve_add", [INT(0), FLOAT(-8.951000213623047), FLOAT(39.670989990234375), FLOAT(315.1949462890625)])
    CallFunction("chr_curve_add", [INT(0), FLOAT(20.96399688720703), FLOAT(39.97599792480469), FLOAT(305.22998046875)])
    CallFunction("chr_curve_to", [INT(0), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_curve_reset", [INT(4)])
    CallFunction("chr_curve_add", [INT(4), FLOAT(-10.10799789428711), FLOAT(39.66899108886719), FLOAT(315.7689208984375)])
    CallFunction("chr_curve_add", [INT(4), FLOAT(19.545997619628906), FLOAT(39.95899963378906), FLOAT(305.5880126953125)])
    CallFunction("chr_curve_to", [INT(4), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.02499999850988388)])
    CallFunction("chr_curve_reset", [INT(1)])
    CallFunction("chr_curve_add", [INT(1), FLOAT(-10.979000091552734), FLOAT(39.66999816894531), FLOAT(316.701904296875)])
    CallFunction("chr_curve_add", [INT(1), FLOAT(18.087997436523438), FLOAT(39.95298767089844), FLOAT(305.14599609375)])
    CallFunction("chr_curve_to", [INT(1), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_curve_reset", [INT(65)])
    CallFunction("chr_curve_add", [INT(65), FLOAT(-9.28499984741211), FLOAT(39.69999694824219), FLOAT(316.64794921875)])
    CallFunction("chr_curve_add", [INT(65), FLOAT(20.368995666503906), FLOAT(39.993988037109375), FLOAT(306.4678955078125)])
    CallFunction("chr_curve_to", [INT(65), FLOAT(4.0), INT(2), INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvXerosFootSE_LOOP', FLOAT(0.0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_curve_reset", [INT(64)])
    CallFunction("chr_curve_add", [INT(64), FLOAT(-9.83599853515625), FLOAT(41.144989013671875), FLOAT(316.35791015625)])
    CallFunction("chr_curve_add", [INT(64), FLOAT(19.819000244140625), FLOAT(41.0159912109375), FLOAT(306.177978515625)])
    CallFunction("chr_curve_to", [INT(64), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("sound_play_se", [INT(41087), FLOAT(-10.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_curve_reset", [INT(10)])
    CallFunction("chr_curve_add", [INT(10), FLOAT(-10.765998840332031), FLOAT(39.64599609375), FLOAT(315.2689208984375)])
    CallFunction("chr_curve_add", [INT(10), FLOAT(19.33899688720703), FLOAT(39.968994140625), FLOAT(304.6669921875)])
    CallFunction("chr_curve_to", [INT(10), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_curve_reset", [INT(19)])
    CallFunction("chr_curve_add", [INT(19), FLOAT(-10.285999298095703), FLOAT(39.70098876953125), FLOAT(317.782958984375)])
    CallFunction("chr_curve_add", [INT(19), FLOAT(18.61199951171875), FLOAT(39.96299743652344), FLOAT(306.2899169921875)])
    CallFunction("chr_curve_to", [INT(19), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.476999282836914), FLOAT(40.86000061035156), FLOAT(314.012939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-8.071998596191406), FLOAT(41.41499328613281), FLOAT(317.4739990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.192999839782715), FLOAT(41.18798828125), FLOAT(314.427001953125), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("wait", [INT(2)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3a218
    set_current_function("EV_02C_16_00_END")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightElbowRoll', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftElbowRoll', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftForeArm', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightForeArm', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'LeftArm', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'RightArm', UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1><C2>Renne</C> has temporarily joined the party.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_ResetCostume', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(39.81298828125), UNDEF(0x0), FLOAT(305.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_16_00_END

    CallFunction("chr_delete_joint_controller", [INT(1), 'RightElbowRoll', FLOAT(0.0), INT(0)])
    CallFunction("chr_delete_joint_controller", [INT(1), 'LeftElbowRoll', FLOAT(0.0), INT(0)])
    CallFunction("chr_delete_joint_controller", [INT(1), 'LeftForeArm', FLOAT(0.0), INT(0)])
    CallFunction("chr_delete_joint_controller", [INT(1), 'RightForeArm', FLOAT(0.0), INT(0)])
    CallFunction("chr_delete_joint_controller", [INT(1), 'LeftArm', FLOAT(0.0), INT(0)])
    CallFunction("chr_delete_joint_controller", [INT(1), 'RightArm', FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1><C2>Renne</C> entrou temporariamente no grupo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("party_is_join", [INT(8), INT(0)])
    JumpWhenFalse("Loc_31", LoadResult(0))
    CallFunctionFromAnotherScript("system2", "ED9_3_ResetCostume", [INT(8)])
    CallFunction("party_separate", [INT(8), INT(-1)])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(5850), INT(0)])
    JumpWhenFalse("Loc_32", LoadResult(0))
    CallFunction("party_separate", [INT(5850), INT(-1)])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(11133), INT(0)])
    JumpWhenFalse("Loc_33", LoadResult(0))
    CallFunction("party_separate", [INT(11133), INT(-1)])

    Label("Loc_33")

    CallFunction("party_join", [INT(19), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(8.0), FLOAT(39.81298828125), FLOAT(305.0), FLOAT(90.0)])
    CallFunction("camera_rotate", [FLOAT(7.0), FLOAT(90.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3a50a
    set_current_function("QSM002_00_00")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(7710), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.777000427246094), UNDEF(0x0), FLOAT(41.03399658203125), UNDEF(0x0), FLOAT(370.7889404296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7639999389648438), UNDEF(0x0), FLOAT(144.67596435546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.545999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.666999816894531), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(371.31591796875), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-15.532997131347656), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(371.4149169921875), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.80999755859375), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(371.5609130859375), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-15.125999450683594), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(372.23291015625), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-14.118999481201172), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(372.35693359375), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-16.05699920654297), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(371.947998046875), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-12.979000091552734), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(372.093994140625), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.946998596191406), UNDEF(0x0), FLOAT(42.438995361328125), UNDEF(0x0), FLOAT(369.847900390625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.565998077392578), UNDEF(0x0), FLOAT(169.28399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.671998977661133), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43000), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.725997924804688), UNDEF(0x0), FLOAT(41.13499450683594), UNDEF(0x0), FLOAT(371.3779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2879996299743652), UNDEF(0x0), FLOAT(9.161998748779297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.001999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), 'Aaah... This place is always so peaceful, no matter', UNDEF(0x0), INT(10), UNDEF(0x0), 'when I come here.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'If not for the monsters that pop up every now and', UNDEF(0x0), INT(10), UNDEF(0x0), "then, it'd be perfect.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Let's get this done quick so I can cast a line or two.", UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "If you want to fish after, that's all well and good, but", UNDEF(0x0), INT(10), UNDEF(0x0), "don't forget, we're doing this for the safety of the", UNDEF(0x0), INT(10), UNDEF(0x0), 'guests here.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM002_00_00

    CallFunction("EVENT_BEGIN", [INT(7710)])
    CallFunction("camera_lookat", [FLOAT(-14.777000427246094), FLOAT(41.03399658203125), FLOAT(370.7889404296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.7639999389648438), FLOAT(144.67596435546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.545999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(65535))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(65535))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_2P", [INT(2), LoadInt(-24), LoadInt(-16)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_2P", [INT(3), LoadInt(-28), LoadInt(-20)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_2P", [INT(4), LoadInt(-32), LoadInt(-24)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), '', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_1"), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_1"), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-14.666999816894531), FLOAT(40.0), FLOAT(371.31591796875), FLOAT(175.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-15.532997131347656), FLOAT(40.0), FLOAT(371.4149169921875), FLOAT(175.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.80999755859375), FLOAT(40.0), FLOAT(371.5609130859375), FLOAT(175.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-15.125999450683594), FLOAT(40.0), FLOAT(372.23291015625), FLOAT(175.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-14.118999481201172), FLOAT(40.0), FLOAT(372.35693359375), FLOAT(175.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-16.05699920654297), FLOAT(40.0), FLOAT(371.947998046875), FLOAT(175.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(-12.979000091552734), FLOAT(40.0), FLOAT(372.093994140625), FLOAT(175.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(20.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosiLoop', INT(0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#E_0#M_0#B_0'])
    JumpWhenFalse("Loc_34", LoadVar("VAR_4"))
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])

    Label("Loc_34")

    CallFunction("camera_lookat", [FLOAT(-16.946998596191406), FLOAT(42.438995361328125), FLOAT(369.847900390625), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.565998077392578), FLOAT(169.28399658203125), FLOAT(-0.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.671998977661133), FLOAT(4.0), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43000)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.9499998092651367)])
    CallFunction("camera_lookat", [FLOAT(-14.725997924804688), FLOAT(41.13499450683594), FLOAT(371.3779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.2879996299743652), FLOAT(9.161998748779297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.001999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(10), '<#E_4#M_0#B_0>', 'Aaah... Esse lugar é sempre tão pacífico, não importa', INT(10), 'quando eu venha aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Se não fosse pelos monstros que aparecem de vez', INT(10), 'em quando, seria perfeito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'Vamos acabar logo com isso pra eu poder pescar um pouco.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTeburi'])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_A#B_0>', 'Se quiser pescar depois, tudo bem, mas não esqueça,', INT(10), 'estamos fazendo isso pela segurança dos', INT(10), 'visitantes aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0x3ae78
    set_current_function("QSM002_00_00_END")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-14.680000305175781), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(371.43896484375), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM002_00_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-14.680000305175781), FLOAT(40.0), FLOAT(371.43896484375), FLOAT(175.0)])
    CallFunction("camera_rotate", [FLOAT(6.0), FLOAT(175.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3aef0
    set_current_function("QSM002_01_00")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(7711), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.584999084472656), UNDEF(0x0), FLOAT(40.69898986816406), UNDEF(0x0), FLOAT(259.69189453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3479999303817749), UNDEF(0x0), FLOAT(122.447998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0619993209838867), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43000), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM002_01_00

    CallFunction("EVENT_BEGIN", [INT(7711)])
    CallFunction("camera_lookat", [FLOAT(6.584999084472656), FLOAT(40.69898986816406), FLOAT(259.69189453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.3479999303817749), FLOAT(122.447998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0619993209838867), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43000)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSM002_01_00_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b133
    set_current_function("QSM002_01_00_END")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [INT(34841), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(6.175998687744141), UNDEF(0x0), FLOAT(39.608001708984375), UNDEF(0x0), FLOAT(260.430908203125), UNDEF(0x0), FLOAT(307.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM002_01_00_END

    CallFunction("QSM002_01_00_SELECT_00", [])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_35", equal(LoadResult(0), INT(0)))
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    JUMP('Loc_36')

    Label("Loc_35")

    CallFunction("reset_flag", [INT(34841)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(6.175998687744141), FLOAT(39.608001708984375), FLOAT(260.430908203125), FLOAT(307.3759765625)])
    CallFunction("EVENT_END", [])

    Label("Loc_36")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b1df
    set_current_function("QSM002_01_00_SELECT_00")
    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Head Deep into the Park', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Head Deep into the Park', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QSM002_01_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_37", equal(LoadResult(0), INT(-1)))
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Vá para o Fundo do Parque', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Deixar pra lá', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_38", LoadResult(0))
    CallFunction("set_global_work", [INT(0), INT(1)])
    JUMP('Loc_39')

    Label("Loc_38")

    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])

    Label("Loc_39")

    POP(4)

    Label("Loc_37")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b330
    set_current_function("QSM002_02_01")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(7714), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM002_02_01

    CallFunction("EVENT_BEGIN", [INT(7714)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b3ab
    set_current_function("QSM002_02_01_END")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(6.175998687744141), UNDEF(0x0), FLOAT(39.608001708984375), UNDEF(0x0), FLOAT(260.430908203125), UNDEF(0x0), FLOAT(307.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM002_02_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(6.175998687744141), FLOAT(39.608001708984375), FLOAT(260.430908203125), FLOAT(307.3759765625)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b3f0
    set_current_function("ST_Back_Town")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(9038), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0)],
    )

#Instructions ST_Back_Town

    CallFunction("ST_PLAY", [INT(9038), FLOAT(175.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b41a
    set_current_function("ST_To_m3010")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(9039), UNDEF(0x0), FLOAT(-50.0), UNDEF(0x0)],
    )

#Instructions ST_To_m3010

    CallFunction("ST_PLAY", [INT(9039), FLOAT(-50.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b444
    set_current_function("ST_To_m5000")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(9039), UNDEF(0x0), FLOAT(-205.0), UNDEF(0x0)],
    )

#Instructions ST_To_m5000

    CallFunction("ST_PLAY", [INT(9039), FLOAT(-205.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b46e
    set_current_function("LP_Statue")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Sheena Dirke  1080 - 1160', UNDEF(0x0), INT(10), UNDEF(0x0), 'Mother and leader of the Calvardian Revolution who', UNDEF(0x0), INT(10), UNDEF(0x0), 'brought us democracy.', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Statue

    CallFunction("LP_BEGIN", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Sheena Dirke  1080 - 1160', INT(10), 'Mãe e líder da Revolução Calvardiana que', INT(10), 'nos trouxe a democracia.'])
    CallFunction("wait_prompt", [])
    CallFunction("LP_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b4ce
    set_current_function("EV_MapJump")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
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
#original file addr: 0x3b526
    set_current_function("Gaya_A_098")
    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_098

    CallFunction("sound_play_voice3D", [INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b59b
    set_current_function("Gaya_A_165")
    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_165

    CallFunction("sound_play_voice3D", [INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b610
    set_current_function("Gaya_A_173")
    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_173

    CallFunction("sound_play_voice3D", [INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b685
    set_current_function("AV_02C_0014")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = ['AV_02C_0014', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(393), UNDEF(0x0)],
    )

#Instructions AV_02C_0014

    CallFunction("map_event_box_set_enable", ['AV_02C_0014', INT(0)])
    CallFunction("avoice_play", [INT(393), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()