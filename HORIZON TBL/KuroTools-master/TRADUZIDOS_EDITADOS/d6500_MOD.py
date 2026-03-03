from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d6500",
	varin= [],
	varout= [],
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
	name= "CHR_LOOK_DOWN",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(30), FLOAT(0.2999999523162842)],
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
	name= "CHR_LOOK_RIGHT",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(30), FLOAT(0.2999999523162842)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_MOVE_TURN_DASH",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(170.0), FLOAT(4.0)],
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
	name= "CHR_SETARM",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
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
	name= "CHR_SET_POS_REL",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "CN_07_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_07_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_07_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_07_01_01_END",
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
	name= "ConnectEnd",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "EMO_HIYAASE",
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
	name= "EV_01_05_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_05_03_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_06_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_06_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_AARON_ATK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_BERGARD_ATK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_BTL_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_BTL_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_BTL_3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_RISETTE_ATK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_00_VAN_ATK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_07_01_END",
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
	name= "PARTY_ANI_DISARM",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.04999999701976776)],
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
	name= "QSM004_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM004_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM004_00_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM004_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM004_00_01_END",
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
	name= "SET_TALK_FLAG",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "ST_PLAY",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ST_Town",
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
	name= "TK_02C_1_01_SHANNON_MAKINO",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MAKINO",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_SHANNON",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_MAKINO",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_SHANNON",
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
	name= "chr_move_to_chr_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0)],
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
	name= "chr_turn_to_fit_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(3)],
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
	name= "effect_set_transform_equip",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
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
	name= "map_entry_jump",
	input_args  = [UNDEF(0x1)],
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
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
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
	name= "party_change",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_copy",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "party_is_reserve",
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
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_end",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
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
	name= "ui_boss_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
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
	name= "ui_open_phone_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(65535), INT(0)],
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
#original file addr: 0x1c39c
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
#original file addr: 0x1c3ae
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
#original file addr: 0x1c3c4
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
#original file addr: 0x1c3da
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
#original file addr: 0x1c3f5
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
#original file addr: 0x1c40b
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
#original file addr: 0x1c435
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
#original file addr: 0x1c450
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
#original file addr: 0x1c46b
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
#original file addr: 0x1c490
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
#original file addr: 0x1c4b0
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
#original file addr: 0x1c4cb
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
#original file addr: 0x1c4ff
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
#original file addr: 0x1c529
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
#original file addr: 0x1c53f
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
#original file addr: 0x1c55a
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
#original file addr: 0x1c57a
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
#original file addr: 0x1c5a4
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
#original file addr: 0x1c5ba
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
#original file addr: 0x1c5df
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
#original file addr: 0x1c604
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
#original file addr: 0x1c629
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
#original file addr: 0x1c649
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
#original file addr: 0x1c678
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
#original file addr: 0x1c6a7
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
#original file addr: 0x1c6d6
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
#original file addr: 0x1c6fb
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
#original file addr: 0x1c720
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
#original file addr: 0x1c73b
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
#original file addr: 0x1c760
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
#original file addr: 0x1c785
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
#original file addr: 0x1c79b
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
#original file addr: 0x1c7b6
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
#original file addr: 0x1c7c3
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
#original file addr: 0x1c7e3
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
#original file addr: 0x1c81c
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
#original file addr: 0x1c837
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
#original file addr: 0x1c857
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
#original file addr: 0x1c869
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
#original file addr: 0x1c884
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
#original file addr: 0x1c89a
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
#original file addr: 0x1c8a7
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
#original file addr: 0x1c8cc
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
#original file addr: 0x1c8e2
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
#original file addr: 0x1c8f8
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
#original file addr: 0x1c913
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
#original file addr: 0x1c92e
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
#original file addr: 0x1c940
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
#original file addr: 0x1c956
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
#original file addr: 0x1c97b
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
#original file addr: 0x1c996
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
#original file addr: 0x1c9bb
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
#original file addr: 0x1c9db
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
#original file addr: 0x1c9fb
    set_current_function("chr_move_to_chr_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(68), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_chr_pos

    Command("Cmd_characters_44", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ca34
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
#original file addr: 0x1ca4a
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
#original file addr: 0x1ca65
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
#original file addr: 0x1ca85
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
#original file addr: 0x1caa0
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
#original file addr: 0x1cad9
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
#original file addr: 0x1caf4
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
#original file addr: 0x1cb28
    set_current_function("EMO_PA")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cb67
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cba6
    set_current_function("EMO_TEN")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cbe5
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cc24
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
#original file addr: 0x1cc53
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
#original file addr: 0x1cc6e
    set_current_function("chr_turn_to_fit_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(147), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_fit_chr

    Command("Cmd_characters_93", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cc9d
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
#original file addr: 0x1ccb4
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
#original file addr: 0x1ccc6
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
#original file addr: 0x1cceb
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
#original file addr: 0x1cd15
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
#original file addr: 0x1cd35
    set_current_function("party_change")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_change

    Command("Cmd_party_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cd4b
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
#original file addr: 0x1cd62
    set_current_function("party_is_reserve")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_reserve

    Command("Cmd_party_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cd79
    set_current_function("party_copy")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_copy

    Command("Cmd_party_1A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cd94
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
#original file addr: 0x1cdaf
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
#original file addr: 0x1cded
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
#original file addr: 0x1ce0d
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
#original file addr: 0x1ce37
    set_current_function("TALK_END")
    add_struct(
	id = 133,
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
#original file addr: 0x1ce80
    set_current_function("SET_TALK_FLAG")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetTalkFlag', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SET_TALK_FLAG

    CallFunctionFromAnotherScript("system", "SetTalkFlag", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ce9f
    set_current_function("ST_PLAY")
    add_struct(
	id = 144,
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
#original file addr: 0x1ceef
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
#original file addr: 0x1cf0e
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
#original file addr: 0x1cf35
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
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
#original file addr: 0x1cf96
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
#original file addr: 0x1cfae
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
#original file addr: 0x1cfd2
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
#original file addr: 0x1cfea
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
#original file addr: 0x1d002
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
#original file addr: 0x1d022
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
#original file addr: 0x1d02b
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
#original file addr: 0x1d038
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
#original file addr: 0x1d058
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
#original file addr: 0x1d073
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
#original file addr: 0x1d080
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
#original file addr: 0x1d096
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
#original file addr: 0x1d0bb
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
#original file addr: 0x1d0db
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
#original file addr: 0x1d105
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
#original file addr: 0x1d11b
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
#original file addr: 0x1d12d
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
#original file addr: 0x1d13f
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
#original file addr: 0x1d164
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
#original file addr: 0x1d193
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
#original file addr: 0x1d1db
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
#original file addr: 0x1d232
    set_current_function("effect_set_transform_equip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform_equip

    Command("Cmd_unknown_5_06", [LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_15", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d28e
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
#original file addr: 0x1d2e5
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
#original file addr: 0x1d300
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
#original file addr: 0x1d334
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
#original file addr: 0x1d359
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
#original file addr: 0x1d399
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
#original file addr: 0x1d3b9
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
#original file addr: 0x1d3ed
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
#original file addr: 0x1d403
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
#original file addr: 0x1d428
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
#original file addr: 0x1d452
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
#original file addr: 0x1d47c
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
#original file addr: 0x1d4d8
    set_current_function("screen_blur_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_end

    Command("Cmd_unknown_8_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d4f3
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
#original file addr: 0x1d509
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
#original file addr: 0x1d529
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
#original file addr: 0x1d54e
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
#original file addr: 0x1d569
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
#original file addr: 0x1d57f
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
#original file addr: 0x1d5a4
    set_current_function("ui_boss_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_boss_name_visual

    Command("Cmd_ui_09", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d5c9
    set_current_function("ui_open_phone_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_phone_cutin

    Command("Cmd_ui_0C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d5f8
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
#original file addr: 0x1d613
    set_current_function("CROSS_FADE")
    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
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
#original file addr: 0x1d653
    set_current_function("DOF_ON")
    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 173,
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
#original file addr: 0x1d701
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
#original file addr: 0x1d737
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
#original file addr: 0x1d76d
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
#original file addr: 0x1d7a3
    set_current_function("CHR_LOOK_DOWN")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_LOOK_DOWN

    CallFunction("chr_look_dir", [LoadVar("PARAM_2"), negative(LoadVar("PARAM_1")), FLOAT(0.0), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d7d3
    set_current_function("CHR_LOOK_RIGHT")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_LOOK_RIGHT

    CallFunction("chr_look_dir", [LoadVar("PARAM_2"), FLOAT(0.0), negative(LoadVar("PARAM_1")), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d803
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 101,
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
#original file addr: 0x1d84c
    set_current_function("CHR_MOVE_TURN_DASH")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_MOVE_TURN_DASH

    CallFunction("chr_move_to", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_0"), INT(3), INT(4194304)])
    CallFunction("chr_set_move_end_turn", [LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(3), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d8b5
    set_current_function("PARTY_LOOK_CHR")
    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_LOOK_CHR

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_4", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(0))))
    CallFunction("chr_look_chr", [INT(0), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_5", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(15))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(15), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_6", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(1))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(1), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_7", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(2))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(2), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_8", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(3))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(3), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_9", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(6))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(6), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_10", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(4))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(4), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_11", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(10))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(10), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_12", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(5))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(5), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_13", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(11))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(11), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_14", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(9))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(9), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_15", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(8))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(8), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_16", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(63))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(63), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_17", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(62))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(62), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_18", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(107))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(107), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_19", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(12))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(12), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_20", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(13))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(13), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_21", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(7))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(7), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_22", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(14))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(14), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_23", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(112))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(112), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_24", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(159))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(159), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_25", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(17))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(17), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_26", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(18))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(18), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_27", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(19))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(19), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_28", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(149))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(149), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_29", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(20))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(20), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_30", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(22))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(22), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_31", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(21))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(21), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_32", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(169))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(169), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_33", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(151))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(151), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_33")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_34", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(152))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(152), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_34")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_35", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(23))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(23), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_35")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_36", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(24))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(24), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_36")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_37", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(173))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(173), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_37")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_38", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(183))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(183), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_38")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_39", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(121))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(121), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_39")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1e9d4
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

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_2"), INT(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_40")

    JumpWhenFalse("Loc_42", equal(LoadVar("PARAM_2"), INT(15)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("PARAM_2"), INT(2)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(LoadVar("PARAM_2"), INT(3)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("PARAM_2"), INT(6)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("PARAM_2"), INT(10)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("PARAM_2"), INT(5)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("PARAM_2"), INT(11)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_50")

    JumpWhenFalse("Loc_51", equal(LoadVar("PARAM_2"), INT(9)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_51")

    JumpWhenFalse("Loc_52", equal(LoadVar("PARAM_2"), INT(8)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_52")

    JumpWhenFalse("Loc_53", equal(LoadVar("PARAM_2"), INT(63)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_53")

    JumpWhenFalse("Loc_54", equal(LoadVar("PARAM_2"), INT(62)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_54")

    JumpWhenFalse("Loc_55", equal(LoadVar("PARAM_2"), INT(107)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_55")

    JumpWhenFalse("Loc_56", equal(LoadVar("PARAM_2"), INT(12)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_56")

    JumpWhenFalse("Loc_57", equal(LoadVar("PARAM_2"), INT(13)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_57")

    JumpWhenFalse("Loc_58", equal(LoadVar("PARAM_2"), INT(7)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_58")

    JumpWhenFalse("Loc_59", equal(LoadVar("PARAM_2"), INT(14)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_59")

    JumpWhenFalse("Loc_60", equal(LoadVar("PARAM_2"), INT(101)))
    Command("SetAnimation", [INT(101), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(101), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_60")

    JumpWhenFalse("Loc_61", equal(LoadVar("PARAM_2"), INT(100)))
    Command("SetAnimation", [INT(100), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(100), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_61")

    JumpWhenFalse("Loc_62", equal(LoadVar("PARAM_2"), INT(110)))
    Command("SetAnimation", [INT(110), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(110), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_62")

    JumpWhenFalse("Loc_63", equal(LoadVar("PARAM_2"), INT(103)))
    Command("SetAnimation", [INT(103), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(103), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_63")

    JumpWhenFalse("Loc_64", equal(LoadVar("PARAM_2"), INT(113)))
    Command("SetAnimation", [INT(113), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(113), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_64")

    JumpWhenFalse("Loc_65", equal(LoadVar("PARAM_2"), INT(124)))
    Command("SetAnimation", [INT(124), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(124), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_65")

    JumpWhenFalse("Loc_66", equal(LoadVar("PARAM_2"), INT(125)))
    Command("SetAnimation", [INT(125), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(125), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_66")

    JumpWhenFalse("Loc_67", equal(LoadVar("PARAM_2"), INT(112)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_67")

    JumpWhenFalse("Loc_68", equal(LoadVar("PARAM_2"), INT(17)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("PARAM_2"), INT(18)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_69")

    JumpWhenFalse("Loc_70", equal(LoadVar("PARAM_2"), INT(19)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_70")

    JumpWhenFalse("Loc_71", equal(LoadVar("PARAM_2"), INT(158)))
    Command("SetAnimation", [INT(158), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(158), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_71")

    JumpWhenFalse("Loc_72", equal(LoadVar("PARAM_2"), INT(159)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_72")

    JumpWhenFalse("Loc_73", equal(LoadVar("PARAM_2"), INT(149)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_73")

    JumpWhenFalse("Loc_74", equal(LoadVar("PARAM_2"), INT(151)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_74")

    JumpWhenFalse("Loc_75", equal(LoadVar("PARAM_2"), INT(152)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_75")

    JumpWhenFalse("Loc_76", equal(LoadVar("PARAM_2"), INT(153)))
    Command("SetAnimation", [INT(153), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(153), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_76")

    JumpWhenFalse("Loc_77", equal(LoadVar("PARAM_2"), INT(104)))
    Command("SetAnimation", [INT(104), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(104), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(104), INT(2), 'AniHamakiSmokeEff', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_77")

    JumpWhenFalse("Loc_78", equal(LoadVar("PARAM_2"), INT(20)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_78")

    JumpWhenFalse("Loc_79", equal(LoadVar("PARAM_2"), INT(22)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_79")

    JumpWhenFalse("Loc_80", equal(LoadVar("PARAM_2"), INT(21)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_80")

    JumpWhenFalse("Loc_81", equal(LoadVar("PARAM_2"), INT(23)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_81")

    JumpWhenFalse("Loc_82", equal(LoadVar("PARAM_2"), INT(24)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_41')

    Label("Loc_82")

    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniEvBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_41")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1f95d
    set_current_function("PARTY_SETARM")
    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
    JumpWhenFalse("Loc_83", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_83")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_84", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_84")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_85", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_85")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_86", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_86")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_87", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_87")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_88", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_88")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_89", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_89")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_90", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_90")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_91", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_91")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_92", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_92")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_93", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_93")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_94", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_94")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_95", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_95")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_96", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_96")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_97", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_97")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_98", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_98")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_99", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_99")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_100", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_100")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_101", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_101")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_102", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_102")

    CallFunction("party_is_join", [INT(108), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(108)])
    JumpWhenFalse("Loc_103", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(108), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(108), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_103")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_104", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_104")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_105", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_105")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_106", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_106")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_107", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_107")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_108", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_108")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_109", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_109")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_110", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_110")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_111", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_111")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_112", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_112")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_113", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_113")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_114", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_114")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_115", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_115")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x209e8
    set_current_function("PARTY_ANI_DISARM")
    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions PARTY_ANI_DISARM

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_116", or2(TopVar("VAR_1"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_116")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_117", or2(TopVar("VAR_1"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_117")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_118", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_118")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_119", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_119")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_120", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_120")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_121", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_121")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_122", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_122")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_123", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_123")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_124", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_124")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_125", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_125")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_126", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(9), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_126")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_127", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_127")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_128", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_128")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_129", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_129")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_130", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(107), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_130")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_131", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_131")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_132", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(13), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_132")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_133", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(7), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_133")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_134", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_134")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_135", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(112), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_135")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_136", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_136")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_137", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_137")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_138", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_138")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_139", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_139")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_140", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(149), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_140")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_141", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_141")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_142", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_142")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_143", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_143")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_144", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_144")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_145", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_145")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_146", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_146")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_147", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_147")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x218cb
    set_current_function("CHR_SHOW")
    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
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
#original file addr: 0x2190a
    set_current_function("CHR_ERASE")
    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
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
#original file addr: 0x21949
    set_current_function("CHR_SET_POS_REL")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions CHR_SET_POS_REL

    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), INT(0), INT(0), INT(3)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x219be
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a00
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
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
#original file addr: 0x21aeb
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b1b
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b40
    set_current_function("MAPOBJ_ENABLE")
    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_ENABLE

    CallFunction("map_obj_reset_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b65
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 129,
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
#original file addr: 0x21bf4
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 128,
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
#original file addr: 0x21c74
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
#original file addr: 0x21c93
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
#original file addr: 0x21cb2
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
#original file addr: 0x21cd1
    set_current_function("ConnectEnd")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnConnectEnd', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ConnectEnd

    CallFunctionFromAnotherScript("system", "OnConnectEnd", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21cf0
    set_current_function("CHR_SET_CAR_RIDE")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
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
#original file addr: 0x21db0
    set_current_function("CHR_RESET_CAR_RIDE")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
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
    JumpWhenFalse("Loc_148", LoadResult(0))
    Command("Cmd_characters_D3", [LoadVar("PARAM_1"), 'LockBackHair', INT(0)])

    Label("Loc_148")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21e95
    set_current_function("Init")
    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d6500', UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d6500', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_d6500'])
    CallFunction("map_load_mons_table", ['t_mon_d6500'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ec8
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2805), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(2805), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2806), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2807), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(2807), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(0), INT(2805), INT(0)])
    CallFunction("set_flag", [INT(2805)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(1), INT(2806), INT(0)])
    CallFunction("map_set_heal_obj", ['HealObj02', INT(0), INT(2807), INT(0)])
    CallFunction("set_flag", [INT(2807)])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_149", isfalse(LoadResult(0)))

    Label("Loc_149")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21fba
    set_current_function("LPST_setting")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_150", LoadResult(0))

    Label("Loc_150")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21fdf
    set_current_function("OBJECT_setting")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['Van_car_00', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['Van_car_01', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['EV_vcar070', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32050), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['EV_vcar070', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32045), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['Van_car_00', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['Van_car_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['Van_car_01', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['Van_car_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['Van_car_00', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['Van_car_01', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['EV_vcar070', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32050), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['EV_vcar070', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32045), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['Van_car_00', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['Van_car_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['Van_car_01', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['Van_car_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("MAPOBJ_DISABLE", ['Van_car_00'])
    CallFunction("MAPOBJ_DISABLE", ['Van_car_01'])
    CallFunction("MAPOBJ_DISABLE", ['EV_vcar070'])
    CallFunction("MAPOBJ_DISABLE", ['HealObj00'])
    CallFunction("MAPOBJ_DISABLE", ['HealObj02'])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_151", LoadResult(0))
    CallFunction("flag", [INT(32050)])
    JumpWhenFalse("Loc_152", isfalse(LoadResult(0)))
    CallFunction("MAPOBJ_ENABLE", ['EV_vcar070'])
    CallFunction("flag", [INT(32045)])
    JumpWhenFalse("Loc_153", LoadResult(0))
    CallFunction("MAPOBJ_ENABLE", ['Van_car_00'])
    CallFunction("map_obj_reset_flag", ['Van_car_00', INT(1024)])
    CallFunction("MAPOBJ_ENABLE", ['HealObj02'])
    CallFunction("map_obj_reset_flag", ['HealObj02', INT(1024)])

    Label("Loc_153")

    JUMP('Loc_151')

    Label("Loc_152")

    CallFunction("MAPOBJ_ENABLE", ['Van_car_01'])
    CallFunction("map_obj_reset_flag", ['Van_car_01', INT(1024)])
    CallFunction("MAPOBJ_ENABLE", ['HealObj00'])
    CallFunction("map_obj_reset_flag", ['HealObj00', INT(1024)])

    Label("Loc_151")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22180
    set_current_function("TK_npc_setting_SHANNON")
#Instructions TK_npc_setting_SHANNON

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22189
    set_current_function("TK_npc_setting_MAKINO")
#Instructions TK_npc_setting_MAKINO

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22192
    set_current_function("TK_SHANNON")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32950), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "It seems it's true that the more often you fish, the", UNDEF(0x0), INT(10), UNDEF(0x0), 'more places you want to try fishing at.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Just the thought is making me want to get out there', UNDEF(0x0), INT(10), UNDEF(0x0), 'and fish in more spots, too!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_SHANNON

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_154", LoadResult(0))
    CallFunction("flag", [INT(32950)])
    JumpWhenFalse("Loc_155", isfalse(LoadResult(0)))
    CallFunction("TK_02C_1_01_SHANNON_MAKINO", [])
    JUMP('Loc_154')

    Label("Loc_155")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Parece que é verdade que quanto mais você pesca, em', INT(10), 'mais lugares você quer tentar pescar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Só de pensar já me dá vontade de sair por aí', INT(10), 'e pescar em mais lugares também!'])
    CallFunction("wait_prompt", [])

    Label("Loc_154")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22278
    set_current_function("TK_MAKINO")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(32950), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'All that aside, there are plenty of other places to visit', UNDEF(0x0), INT(10), UNDEF(0x0), 'besides Longlai.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Langport or Messeldam, for example. I bet they'd", UNDEF(0x0), INT(10), UNDEF(0x0), 'both be pretty fun places to fish.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MAKINO

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_156", LoadResult(0))
    CallFunction("flag", [INT(32950)])
    JumpWhenFalse("Loc_157", isfalse(LoadResult(0)))
    CallFunction("TK_02C_1_01_SHANNON_MAKINO", [])
    JUMP('Loc_156')

    Label("Loc_157")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'Deixando isso de lado, há muitos outros lugares para visitar', INT(10), 'além de Longlai.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'Langport ou Messeldam, por exemplo. Aposto que ambos', INT(10), 'seriam lugares bem divertidos para pescar.'])
    CallFunction("wait_prompt", [])

    Label("Loc_156")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2235e
    set_current_function("TK_02C_1_01_SHANNON_MAKINO")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(33325), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11219), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11220), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(11219), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(11220), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Oh, is that you, Van? What a coincidence running', UNDEF(0x0), INT(10), UNDEF(0x0), 'into you here.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Heehee. Are you all out here to fish, too?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'This is my first time fishing in the western outskirts,', UNDEF(0x0), INT(10), UNDEF(0x0), 'but this really is a cozy little spot.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Oh, I've actually got some extra fishing bait... Here,", UNDEF(0x0), INT(10), UNDEF(0x0), 'let me give you a few.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(10009), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Obtained ', UNDEF(0x0), INT(17), UNDEF(0x0), INT(51), UNDEF(0x0), '<C3> x3<C1>.', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(51), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<k>To tell the truth, I didn't come here to fish, but, hey,", UNDEF(0x0), INT(10), UNDEF(0x0), "I won't say no to castin' a line or two.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(33325), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11220), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Having a scooter really is the best. It lets you go all', UNDEF(0x0), INT(10), UNDEF(0x0), "sorts of places you wouldn't normally make the trek", UNDEF(0x0), INT(10), UNDEF(0x0), 'on foot to see.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Right? I even managed to find a few fishing spots', UNDEF(0x0), INT(10), UNDEF(0x0), 'unique to the outskirts, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But after fishing in a bunch of different spots here,', UNDEF(0x0), INT(10), UNDEF(0x0), "I'm kind of wanting to venture out into the", UNDEF(0x0), INT(10), UNDEF(0x0), 'countryside next.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Oh, me, too! I'd love to be able to check out some", UNDEF(0x0), INT(10), UNDEF(0x0), 'faraway spots like Longlai as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But, well...the trains are packed and every hotel in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'city is booked full by now...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yeah. I suppose as long as we're willing to give up on", UNDEF(0x0), INT(10), UNDEF(0x0), 'being there for the rocket launch, we could make it to', UNDEF(0x0), INT(10), UNDEF(0x0), 'Longlai eventually.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "It's a shame, though... I would've liked to see it while", UNDEF(0x0), INT(10), UNDEF(0x0), 'I was there. Oh, well.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(32950), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(33325), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11219), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11220), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(11219), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(11220), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Oh, is that you, Van? What a coincidence running', UNDEF(0x0), INT(10), UNDEF(0x0), 'into you here.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Heehee. Are you all out here to fish, too?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'This is my first time fishing in the western outskirts,', UNDEF(0x0), INT(10), UNDEF(0x0), 'but this really is a cozy little spot.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Oh, I've actually got some extra fishing bait... Here,", UNDEF(0x0), INT(10), UNDEF(0x0), 'let me give you a few.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(10009), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Obtained ', UNDEF(0x0), INT(17), UNDEF(0x0), INT(51), UNDEF(0x0), '<C3> x3<C1>.', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(51), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<k>To tell the truth, I didn't come here to fish, but, hey,", UNDEF(0x0), INT(10), UNDEF(0x0), "I won't say no to castin' a line or two.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(33325), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(11220), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Having a scooter really is the best. It lets you go all', UNDEF(0x0), INT(10), UNDEF(0x0), "sorts of places you wouldn't normally make the trek", UNDEF(0x0), INT(10), UNDEF(0x0), 'on foot to see.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Right? I even managed to find a few fishing spots', UNDEF(0x0), INT(10), UNDEF(0x0), 'unique to the outskirts, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But after fishing in a bunch of different spots here,', UNDEF(0x0), INT(10), UNDEF(0x0), "I'm kind of wanting to venture out into the", UNDEF(0x0), INT(10), UNDEF(0x0), 'countryside next.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Oh, me, too! I'd love to be able to check out some", UNDEF(0x0), INT(10), UNDEF(0x0), 'faraway spots like Longlai as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11219), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But, well...the trains are packed and every hotel in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'city is booked full by now...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yeah. I suppose as long as we're willing to give up on", UNDEF(0x0), INT(10), UNDEF(0x0), 'being there for the rocket launch, we could make it to', UNDEF(0x0), INT(10), UNDEF(0x0), 'Longlai eventually.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11220), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "It's a shame, though... I would've liked to see it while", UNDEF(0x0), INT(10), UNDEF(0x0), 'I was there. Oh, well.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(32950), UNDEF(0x0)],
    )

#Instructions TK_02C_1_01_SHANNON_MAKINO

    CallFunction("flag", [INT(33325)])
    JumpWhenFalse("Loc_158", isfalse(LoadResult(0)))
    CallFunction("talk_entry", [INT(11219), INT(0), INT(0)])
    CallFunction("talk_entry", [INT(11220), INT(0), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("EMO_PA", [INT(11219), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(11220), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'Ah, é você, Van? Que coincidência encontrar', INT(10), 'você aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Hihi. Vocês todos vieram pescar aqui também?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'É minha primeira vez pescando nos arredores do oeste,', INT(10), 'mas este é realmente um lugarzinho aconchegante.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Ah, na verdade eu tenho umas iscas extras... Aqui,', INT(10), 'deixe-me dar algumas para você.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(10009), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Obteve ', INT(17), INT(51), '<C3> x3<C1>.'])
    CallFunction("item_add", [INT(51), INT(3), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', '<k>Pra falar a verdade, não vim aqui pra pescar, mas, ei,', INT(10), 'não vou recusar lançar a linha uma ou duas vezes.'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(33325)])
    JUMP('Loc_159')

    Label("Loc_158")

    CallFunction("talk_entry", [INT(11219), or1(INT(512), INT(1024)), INT(0)])
    CallFunction("talk_entry", [INT(11220), or1(INT(512), INT(1024)), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Ter uma scooter é bom demais. Te deixa ir a todo', INT(10), 'tipo de lugar que você normalmente não caminharia', INT(10), 'até lá para ver.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'Né? Eu até consegui encontrar alguns pontos de pesca', INT(10), 'únicos nos arredores também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'Mas depois de pescar em um monte de lugares diferentes aqui,', INT(10), 'estou meio que querendo me aventurar pelo', INT(10), 'interior na próxima.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Ah, eu também! Adoraria poder conferir alguns', INT(10), 'lugares distantes como Longlai também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11219), '<#E_0#M_0#B_0>', 'Mas, bem... os trens estão lotados e todos os hotéis da', INT(10), 'cidade já estão com as reservas cheias agora...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'É. Suponho que, se estivermos dispostos a desistir de', INT(10), 'estar lá para o lançamento do foguete, poderíamos chegar a', INT(10), 'Longlai eventualmente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11220), '<#E_0#M_0#B_0>', 'É uma pena, no entanto... eu gostaria de ter visto enquanto', INT(10), 'estivesse lá. Fazer o quê.'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(32950)])

    Label("Loc_159")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2288c
    set_current_function("EV_MapJump")
    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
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
#original file addr: 0x228e4
    set_current_function("EV_01_05_03")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(210), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(90.947998046875), UNDEF(0x0), FLOAT(17.867996215820312), UNDEF(0x0), FLOAT(-17.52899932861328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.979999542236328), UNDEF(0x0), FLOAT(37.81999206542969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(38.67298889160156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point14', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point14', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(206.81195068359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-227.63494873046875), UNDEF(0x0), FLOAT(278.4158935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(123.20599365234375), UNDEF(0x0), FLOAT(19.23199462890625), UNDEF(0x0), FLOAT(6.456998825073242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(85.6409912109375), UNDEF(0x0), FLOAT(6.377998352050781), UNDEF(0x0), FLOAT(-44.50498962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(130.79296875), UNDEF(0x0), FLOAT(6.6139984130859375), UNDEF(0x0), FLOAT(0.052000001072883606), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'pvis_d6500', UNDEF(0x0)],
    )

    add_struct(
	id = 191,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(206.81195068359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-227.63494873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(161.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-213.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(140.0999755859375), UNDEF(0x0), FLOAT(0.2609999179840088), UNDEF(0x0), FLOAT(-173.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(166.30096435546875), UNDEF(0x0), FLOAT(6.536998748779297), UNDEF(0x0), FLOAT(-199.6510009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(144.2049560546875), UNDEF(0x0), FLOAT(0.9389998912811279), UNDEF(0x0), FLOAT(-190.62896728515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(164.074951171875), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-204.0059814453125), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41486), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(140.58599853515625), UNDEF(0x0), FLOAT(0.20499998331069946), UNDEF(0x0), FLOAT(-171.96600341796875), UNDEF(0x0), FLOAT(323.1129150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(139.46795654296875), UNDEF(0x0), FLOAT(0.20399999618530273), UNDEF(0x0), FLOAT(-165.75994873046875), UNDEF(0x0), FLOAT(32.84599304199219), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(139.9019775390625), UNDEF(0x0), FLOAT(0.20299994945526123), UNDEF(0x0), FLOAT(-166.73394775390625), UNDEF(0x0), FLOAT(39.39599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(140.57696533203125), UNDEF(0x0), FLOAT(0.1979999542236328), UNDEF(0x0), FLOAT(-167.126953125), UNDEF(0x0), FLOAT(40.55799865722656), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(140.56298828125), UNDEF(0x0), FLOAT(0.19900000095367432), UNDEF(0x0), FLOAT(-167.90496826171875), UNDEF(0x0), FLOAT(42.12599182128906), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(138.8089599609375), UNDEF(0x0), FLOAT(0.21599996089935303), UNDEF(0x0), FLOAT(-167.010986328125), UNDEF(0x0), FLOAT(37.02799987792969), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(138.36700439453125), UNDEF(0x0), FLOAT(0.218999981880188), UNDEF(0x0), FLOAT(-165.95196533203125), UNDEF(0x0), FLOAT(41.69499206542969), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(140.37298583984375), UNDEF(0x0), FLOAT(2.7869997024536133), UNDEF(0x0), FLOAT(-166.0159912109375), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(140.37298583984375), UNDEF(0x0), FLOAT(0.1940000057220459), UNDEF(0x0), FLOAT(-165.0159912109375), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(140.9010009765625), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(-166.36297607421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9010000228881836), UNDEF(0x0), FLOAT(53.52198791503906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.826000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(140.46697998046875), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(-166.01995849609375), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.99799919128418), UNDEF(0x0), FLOAT(53.58000183105469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.326000213623047), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(140.94500732421875), UNDEF(0x0), FLOAT(0.1929999589920044), UNDEF(0x0), FLOAT(-166.78497314453125), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30936), UNDEF(0x0), '<K>Whoa! This place is SO cool! I can even see Trion', UNDEF(0x0), INT(10), UNDEF(0x0), 'Tower from here!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30937), UNDEF(0x0), "<K>Chill out, small fry. It's just a bit of greenery. Though", UNDEF(0x0), INT(10), UNDEF(0x0), 'I guess it IS a pretty okay view, now that I look at it.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30938), UNDEF(0x0), '<KR>Seeing it all from here definitely puts into perspective', UNDEF(0x0), INT(10), UNDEF(0x0), 'how massive Edith is. It has a population of around', UNDEF(0x0), INT(10), UNDEF(0x0), '850,000 people, correct?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(139.57696533203125), UNDEF(0x0), FLOAT(1.364999771118164), UNDEF(0x0), FLOAT(-166.50396728515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.292999267578125), UNDEF(0x0), FLOAT(-176.4029541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2659997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30939), UNDEF(0x0), "Yes, that's right. Supposedly, it's grown by about", UNDEF(0x0), INT(10), UNDEF(0x0), '80,000 in the last few years or so.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30940), UNDEF(0x0), "I hear they're lookin' to expand some of the districts,", UNDEF(0x0), INT(10), UNDEF(0x0), 'so it might look pretty different in the near future.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(138.82000732421875), UNDEF(0x0), FLOAT(1.3179998397827148), UNDEF(0x0), FLOAT(-157.0899658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-0.4359999895095825), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.190998077392578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(7.055999755859375), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>But let's save the chitchat for later.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Seems they haven't left the area, at least.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Seems they haven't left the area, at the very least.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(139.2969970703125), UNDEF(0x0), FLOAT(0.25899994373321533), UNDEF(0x0), FLOAT(-145.40399169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.13699722290039), UNDEF(0x0), FLOAT(151.97198486328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.46999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(137.51898193359375), UNDEF(0x0), FLOAT(0.03299999237060547), UNDEF(0x0), FLOAT(-147.23297119140625), UNDEF(0x0), FLOAT(355.345947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(138.21197509765625), UNDEF(0x0), FLOAT(0.03899998962879181), UNDEF(0x0), FLOAT(-148.22998046875), UNDEF(0x0), FLOAT(355.3509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(139.69195556640625), UNDEF(0x0), FLOAT(0.020999997854232788), UNDEF(0x0), FLOAT(-148.3599853515625), UNDEF(0x0), FLOAT(1.7049999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(138.52099609375), UNDEF(0x0), FLOAT(0.016999997198581696), UNDEF(0x0), FLOAT(-147.03997802734375), UNDEF(0x0), FLOAT(355.3399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(137.03594970703125), UNDEF(0x0), FLOAT(0.05900000035762787), UNDEF(0x0), FLOAT(-148.531005859375), UNDEF(0x0), FLOAT(355.347900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(136.364990234375), UNDEF(0x0), FLOAT(0.057999998331069946), UNDEF(0x0), FLOAT(-147.58599853515625), UNDEF(0x0), FLOAT(355.3409423828125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(138.761962890625), UNDEF(0x0), FLOAT(2.7869997024536133), UNDEF(0x0), FLOAT(-150.0780029296875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(138.761962890625), UNDEF(0x0), FLOAT(0.04399999976158142), UNDEF(0x0), FLOAT(-149.0780029296875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(137.511962890625), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(-145.58099365234375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(138.1259765625), UNDEF(0x0), FLOAT(0.017999999225139618), UNDEF(0x0), FLOAT(-146.55499267578125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(139.635986328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-146.6009521484375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(138.48699951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-145.42999267578125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(137.032958984375), UNDEF(0x0), FLOAT(0.035999998450279236), UNDEF(0x0), FLOAT(-146.83197021484375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(136.41094970703125), UNDEF(0x0), FLOAT(0.03299999237060547), UNDEF(0x0), FLOAT(-145.77294921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<K>It's one of the guild's Land Carriers. Doesn't look like", UNDEF(0x0), INT(10), UNDEF(0x0), "it's broken down or anything.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<K>Hmm... I don't see Alvis or Regina anywhere. Where", UNDEF(0x0), INT(10), UNDEF(0x0), 'could they be?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(137.54095458984375), UNDEF(0x0), FLOAT(1.425999641418457), UNDEF(0x0), FLOAT(-147.71600341796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.381999969482422), UNDEF(0x0), FLOAT(152.98699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4079999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(137.5269775390625), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(-145.53399658203125), UNDEF(0x0), FLOAT(359.7030029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(138.3280029296875), UNDEF(0x0), FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(-147.20697021484375), UNDEF(0x0), FLOAT(357.0389404296875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(139.6199951171875), UNDEF(0x0), FLOAT(0.01499999687075615), UNDEF(0x0), FLOAT(-147.86798095703125), UNDEF(0x0), FLOAT(358.2059326171875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(138.52996826171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-145.343994140625), UNDEF(0x0), FLOAT(358.751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(137.61395263671875), UNDEF(0x0), FLOAT(0.041999995708465576), UNDEF(0x0), FLOAT(-147.85699462890625), UNDEF(0x0), FLOAT(359.89794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(136.35400390625), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), FLOAT(-145.886962890625), UNDEF(0x0), FLOAT(1.4210000038146973), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(137.10296630859375), UNDEF(0x0), FLOAT(1.61899995803833), UNDEF(0x0), FLOAT(-147.76300048828125), UNDEF(0x0), FLOAT(26.214996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(136.47998046875), UNDEF(0x0), FLOAT(0.06999999284744263), UNDEF(0x0), FLOAT(-148.63299560546875), UNDEF(0x0), FLOAT(32.25898742675781), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousa', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(137.10296630859375), UNDEF(0x0), FLOAT(1.1710000038146973), UNDEF(0x0), FLOAT(-147.76300048828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41088), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(41088), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookLoop', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42016), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(42016), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(137.64996337890625), UNDEF(0x0), FLOAT(1.1939997673034668), UNDEF(0x0), FLOAT(-147.19500732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.78099822998047), UNDEF(0x0), FLOAT(-23.30999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.880000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(137.470947265625), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(-146.05596923828125), UNDEF(0x0), FLOAT(174.69000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(138.656005859375), UNDEF(0x0), FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(-146.99298095703125), UNDEF(0x0), FLOAT(236.928955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(138.35699462890625), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), FLOAT(-147.781982421875), UNDEF(0x0), FLOAT(259.43994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(138.46600341796875), UNDEF(0x0), FLOAT(0.0949999988079071), UNDEF(0x0), FLOAT(-146.28497314453125), UNDEF(0x0), FLOAT(206.68896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(137.61395263671875), UNDEF(0x0), FLOAT(0.047999992966651917), UNDEF(0x0), FLOAT(-147.85699462890625), UNDEF(0x0), FLOAT(359.89794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(136.61199951171875), UNDEF(0x0), FLOAT(0.035999998450279236), UNDEF(0x0), FLOAT(-146.52294921875), UNDEF(0x0), FLOAT(149.001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(137.10296630859375), UNDEF(0x0), FLOAT(1.1710000038146973), UNDEF(0x0), FLOAT(-147.76300048828125), UNDEF(0x0), FLOAT(26.214996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(136.47998046875), UNDEF(0x0), FLOAT(0.052000001072883606), UNDEF(0x0), FLOAT(-148.63299560546875), UNDEF(0x0), FLOAT(32.25898742675781), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<K>Quatre...?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>Are you experiencing some sort of orbal wave', UNDEF(0x0), INT(10), UNDEF(0x0), 'interference?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>Quatre...? Are you getting some kind of interference?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(64), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(44906), UNDEF(0x0), 'Affirmative. However, network noise remains at a', UNDEF(0x0), INT(10), UNDEF(0x0), 'near imperceptible level.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<KR>FIO's right. It shouldn't have any effect on our", UNDEF(0x0), INT(10), UNDEF(0x0), 'comms with it being this low.', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>Yet Hazel said the call randomly dropped.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Yeah. Somethin' stinks about this whole thing. No", UNDEF(0x0), INT(10), UNDEF(0x0), 'doubt about it.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvBattleSE_20', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.EvBattleSE_21', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(117.86099243164062), UNDEF(0x0), FLOAT(4.576999664306641), UNDEF(0x0), FLOAT(-143.86395263671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(123.68597412109375), UNDEF(0x0), FLOAT(4.704999923706055), UNDEF(0x0), FLOAT(-154.54998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(116.5989990234375), UNDEF(0x0), FLOAT(5.590000152587891), UNDEF(0x0), FLOAT(-144.64599609375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>Hmm? What are those sounds...?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(117.86099243164062), UNDEF(0x0), FLOAT(4.576999664306641), UNDEF(0x0), FLOAT(-143.86395263671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(123.68597412109375), UNDEF(0x0), FLOAT(4.704999923706055), UNDEF(0x0), FLOAT(-154.54998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(116.5989990234375), UNDEF(0x0), FLOAT(5.590000152587891), UNDEF(0x0), FLOAT(-144.64599609375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Huh? What're those sounds...?", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), "<KR>Sword clanging and orbal arts...! It's coming from the", UNDEF(0x0), INT(10), UNDEF(0x0), 'other side of that hill!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>So that's where they're at. Guess they're just cleaning", UNDEF(0x0), INT(10), UNDEF(0x0), "house. And it doesn't sound like they're getting", UNDEF(0x0), INT(10), UNDEF(0x0), 'roughed up or anything.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0>', UNDEF(0x0), "<K>(Yeah, doesn't seem like they're in any danger.", UNDEF(0x0), INT(10), UNDEF(0x0), 'But still...)', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(137.678955078125), UNDEF(0x0), FLOAT(1.3959999084472656), UNDEF(0x0), FLOAT(-147.156982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.127998352050781), UNDEF(0x0), FLOAT(143.7769775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.922999382019043), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(136.97296142578125), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(-145.87799072265625), UNDEF(0x0), FLOAT(304.9119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(138.5260009765625), UNDEF(0x0), FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(-146.84796142578125), UNDEF(0x0), FLOAT(291.73193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(138.36798095703125), UNDEF(0x0), FLOAT(0.035999998450279236), UNDEF(0x0), FLOAT(-147.7919921875), UNDEF(0x0), FLOAT(269.1749267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(138.23699951171875), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(-145.58099365234375), UNDEF(0x0), FLOAT(285.4110107421875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(137.61700439453125), UNDEF(0x0), FLOAT(0.047999992966651917), UNDEF(0x0), FLOAT(-147.85198974609375), UNDEF(0x0), FLOAT(293.5609130859375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(136.22900390625), UNDEF(0x0), FLOAT(0.0559999942779541), UNDEF(0x0), FLOAT(-147.08197021484375), UNDEF(0x0), FLOAT(313.9219970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(137.4320068359375), UNDEF(0x0), FLOAT(1.1710000038146973), UNDEF(0x0), FLOAT(-148.44097900390625), UNDEF(0x0), FLOAT(328.969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(137.7760009765625), UNDEF(0x0), FLOAT(0.050999999046325684), UNDEF(0x0), FLOAT(-149.09197998046875), UNDEF(0x0), FLOAT(318.2958984375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Well, we've come all this way. Might as well pop in", UNDEF(0x0), INT(10), UNDEF(0x0), 'and check on them.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B[7]>', UNDEF(0x0), "Let's make our way across and finish up this gig.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Right!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(65), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "I'll need your help, too, XEROS!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv82075', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(44900), UNDEF(0x0), 'RUFF!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_05_03

    CallFunction("EVENT_BEGIN", [INT(210)])
    CallFunction("camera_lookat", [FLOAT(90.947998046875), FLOAT(17.867996215820312), FLOAT(-17.52899932861328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.979999542236328), FLOAT(37.81999206542969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(38.67298889160156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_160", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_160")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_161", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_161")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(65), '', '', INT(0)])
    JumpWhenFalse("Loc_162", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_create", [INT(6), '', '', INT(0)])

    Label("Loc_162")

    JumpWhenFalse("Loc_163", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_163")

    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65), INT(0), INT(0)])
    JumpWhenFalse("Loc_164", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])

    Label("Loc_164")

    JumpWhenFalse("Loc_165", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_165")

    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(64), or1(or1(INT(2), INT(4)), INT(8))])
    CallFunction("chr_set_flag", [INT(65), or1(INT(2), INT(4))])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(1), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    JumpWhenFalse("Loc_166", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point14', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_166")

    JumpWhenFalse("Loc_167", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("CHR_SET_CAR_RIDE", [INT(5), INT(10002), 'Ride_Point14', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_167")

    CallFunction("chr_set_pos", [INT(10002), FLOAT(206.81195068359375), FLOAT(0.0), FLOAT(-227.63494873046875), FLOAT(278.4158935546875)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("DOF_ON", [INT(100), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(123.20599365234375), FLOAT(19.23199462890625), FLOAT(6.456998825073242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(85.6409912109375), FLOAT(6.377998352050781), FLOAT(-44.50498962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(130.79296875), FLOAT(6.6139984130859375), FLOAT(0.052000001072883606), INT(6), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("ui_map_name_visual", [INT(1), 'pvis_d6500', INT(840), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_curve_reset", [INT(10002)])
    CallFunction("chr_curve_add", [INT(10002), FLOAT(206.81195068359375), FLOAT(0.0), FLOAT(-227.63494873046875)])
    CallFunction("chr_curve_add", [INT(10002), FLOAT(161.0), FLOAT(0.0), FLOAT(-213.0)])
    CallFunction("chr_curve_add", [INT(10002), FLOAT(140.0999755859375), FLOAT(0.2609999179840088), FLOAT(-173.5)])
    CallFunction("chr_curve_to", [INT(10002), FLOAT(12.0), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(40500), FLOAT(-3.0), FLOAT(1.5), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(166.30096435546875), FLOAT(6.536998748779297), FLOAT(-199.6510009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(144.2049560546875), FLOAT(0.9389998912811279), FLOAT(-190.62896728515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(164.074951171875), FLOAT(1.4019999504089355), FLOAT(-204.0059814453125), FLOAT(5.5), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_se", [INT(40500), INT(2)])
    CallFunction("sound_play_se", [INT(40508), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41486), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(10002), INT(0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(140.58599853515625), FLOAT(0.20499998331069946), FLOAT(-171.96600341796875), FLOAT(323.1129150390625)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(0), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(4), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(2), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(1), INT(10002)])
    CallFunction("CHR_RESET_CAR_RIDE", [INT(3), INT(10002)])
    JumpWhenFalse("Loc_168", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("CHR_RESET_CAR_RIDE", [INT(6), INT(10002)])

    Label("Loc_168")

    JumpWhenFalse("Loc_169", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("CHR_RESET_CAR_RIDE", [INT(5), INT(10002)])

    Label("Loc_169")

    CallFunction("chr_set_pos", [INT(0), FLOAT(139.46795654296875), FLOAT(0.20399999618530273), FLOAT(-165.75994873046875), FLOAT(32.84599304199219)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(139.9019775390625), FLOAT(0.20299994945526123), FLOAT(-166.73394775390625), FLOAT(39.39599609375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(140.57696533203125), FLOAT(0.1979999542236328), FLOAT(-167.126953125), FLOAT(40.55799865722656)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(140.56298828125), FLOAT(0.19900000095367432), FLOAT(-167.90496826171875), FLOAT(42.12599182128906)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(138.8089599609375), FLOAT(0.21599996089935303), FLOAT(-167.010986328125), FLOAT(37.02799987792969)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(138.36700439453125), FLOAT(0.218999981880188), FLOAT(-165.95196533203125), FLOAT(41.69499206542969)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(140.37298583984375), FLOAT(2.7869997024536133), FLOAT(-166.0159912109375), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(140.37298583984375), FLOAT(0.1940000057220459), FLOAT(-165.0159912109375), FLOAT(90.0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(140.9010009765625), FLOAT(1.3819999694824219), FLOAT(-166.36297607421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.9010000228881836), FLOAT(53.52198791503906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.826000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(140.46697998046875), FLOAT(1.3819999694824219), FLOAT(-166.01995849609375), FLOAT(8.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.99799919128418), FLOAT(53.58000183105469), FLOAT(-0.0), FLOAT(8.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.326000213623047), FLOAT(8.0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(2), FLOAT(140.94500732421875), FLOAT(0.1929999589920044), FLOAT(-166.78497314453125), FLOAT(0.7999999523162842), INT(1), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#E_4#M_4#B_0>', INT(11), INT(30936), '<K>Uau! Esse lugar é MUITO legal! Dá até pra ver a Torre', INT(10), 'Trion daqui!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyote', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(3), '<#E_8#M_0#B_0>', INT(11), INT(30937), '<K>Relaxa aí, pirralho. É só um pouco de mato. Embora', INT(10), 'eu ache que É uma vista bem ok, agora que estou olhando.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(4), INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_0#M_A#B_0>', INT(11), INT(30938), '<KR>Ver tudo daqui definitivamente coloca em perspectiva', INT(10), 'o quão enorme Edith é. Tem uma população de cerca de', INT(10), '850.000 pessoas, correto?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(139.57696533203125), FLOAT(1.364999771118164), FLOAT(-166.50396728515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.292999267578125), FLOAT(-176.4029541015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2659997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(1), INT(4), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvWait2', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', INT(11), INT(30939), 'Sim, isso mesmo. Supostamente, cresceu cerca de', INT(10), '80.000 nos últimos anos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', INT(11), INT(30940), 'Ouvi dizer que estão querendo expandir alguns distritos,', INT(10), 'então pode parecer bem diferente num futuro próximo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(0), FLOAT(0.0), FLOAT(-45.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi', INT(-1), INT(1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(138.82000732421875), FLOAT(1.3179998397827148), FLOAT(-157.0899658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.009999997913837433), FLOAT(-0.4359999895095825), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.190998077392578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHuanEnd', INT(-1), INT(1)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyoteEnd', INT(-1), INT(1)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_flag", [INT(4), INT(2)])
    CallFunction("chr_turn_to", [LoadVar("VAR_0"), FLOAT(7.055999755859375), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Mas vamos deixar o papo furado pra depois.'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_170", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', '<KR>Parece que eles não deixaram a área, pelo menos.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_171')

    Label("Loc_170")

    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '<KR>Parece que eles não deixaram a área, pelo menos.'])
    CallFunction("wait_prompt", [])

    Label("Loc_171")

    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(139.2969970703125), FLOAT(0.25899994373321533), FLOAT(-145.40399169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.13699722290039), FLOAT(151.97198486328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.46999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_reset_flag", [INT(4), INT(2)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(137.51898193359375), FLOAT(0.03299999237060547), FLOAT(-147.23297119140625), FLOAT(355.345947265625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(138.21197509765625), FLOAT(0.03899998962879181), FLOAT(-148.22998046875), FLOAT(355.3509521484375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(139.69195556640625), FLOAT(0.020999997854232788), FLOAT(-148.3599853515625), FLOAT(1.7049999237060547)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(138.52099609375), FLOAT(0.016999997198581696), FLOAT(-147.03997802734375), FLOAT(355.3399658203125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(137.03594970703125), FLOAT(0.05900000035762787), FLOAT(-148.531005859375), FLOAT(355.347900390625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(136.364990234375), FLOAT(0.057999998331069946), FLOAT(-147.58599853515625), FLOAT(355.3409423828125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(138.761962890625), FLOAT(2.7869997024536133), FLOAT(-150.0780029296875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(138.761962890625), FLOAT(0.04399999976158142), FLOAT(-149.0780029296875), FLOAT(90.0)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(0), FLOAT(137.511962890625), FLOAT(0.013999998569488525), FLOAT(-145.58099365234375), multiply(FLOAT(1.0), FLOAT(1.0999999046325684)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(1), FLOAT(138.1259765625), FLOAT(0.017999999225139618), FLOAT(-146.55499267578125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(2), FLOAT(139.635986328125), FLOAT(0.0), FLOAT(-146.6009521484375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(3), FLOAT(138.48699951171875), FLOAT(0.0), FLOAT(-145.42999267578125), multiply(FLOAT(1.0), FLOAT(1.0999999046325684)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(4), FLOAT(137.032958984375), FLOAT(0.035999998450279236), FLOAT(-146.83197021484375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [LoadVar("VAR_0"), FLOAT(136.41094970703125), FLOAT(0.03299999237060547), FLOAT(-145.77294921875), multiply(FLOAT(1.0), FLOAT(1.0999999046325684)), INT(1), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_2#B_0>', '<K>É um dos Transportes Terrestres da guilda. Não parece', INT(10), 'que está quebrado nem nada.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_AROUND_R", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', '<K>Hmm... Não vejo Alvis nem Regina em lugar nenhum. Onde', INT(10), 'será que eles estão?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(137.54095458984375), FLOAT(1.425999641418457), FLOAT(-147.71600341796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.381999969482422), FLOAT(152.98699951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4079999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_0#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(137.5269775390625), FLOAT(0.009999997913837433), FLOAT(-145.53399658203125), FLOAT(359.7030029296875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(138.3280029296875), FLOAT(0.023999996483325958), FLOAT(-147.20697021484375), FLOAT(357.0389404296875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(139.6199951171875), FLOAT(0.01499999687075615), FLOAT(-147.86798095703125), FLOAT(358.2059326171875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(138.52996826171875), FLOAT(0.0), FLOAT(-145.343994140625), FLOAT(358.751953125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(137.61395263671875), FLOAT(0.041999995708465576), FLOAT(-147.85699462890625), FLOAT(359.89794921875)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(136.35400390625), FLOAT(0.034999996423721313), FLOAT(-145.886962890625), FLOAT(1.4210000038146973)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(137.10296630859375), FLOAT(1.61899995803833), FLOAT(-147.76300048828125), FLOAT(26.214996337890625)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(136.47998046875), FLOAT(0.06999999284744263), FLOAT(-148.63299560546875), FLOAT(32.25898742675781)])
    CallFunction("chr_set_alpha", [INT(64), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(65), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvPhoneSousa', INT(-1), INT(1)])
    CallFunction("chr_reset_flag", [INT(64), INT(2)])
    CallFunction("chr_reset_flag", [INT(65), INT(2)])
    CallFunction("chr_set_alpha", [INT(64), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(65), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("chr_move_to", [INT(64), FLOAT(137.10296630859375), FLOAT(1.1710000038146973), FLOAT(-147.76300048828125), multiply(FLOAT(0.7999999523162842), FLOAT(0.19999998807907104)), INT(0), INT(64)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41088), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(41088), FLOAT(0.5)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvPhoneLookLoop', INT(1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42016), FLOAT(-5.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(42016), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(137.64996337890625), FLOAT(1.1939997673034668), FLOAT(-147.19500732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.78099822998047), FLOAT(-23.30999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.880000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(137.470947265625), FLOAT(0.019999995827674866), FLOAT(-146.05596923828125), FLOAT(174.69000244140625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(138.656005859375), FLOAT(0.023999996483325958), FLOAT(-146.99298095703125), FLOAT(236.928955078125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(138.35699462890625), FLOAT(0.034999996423721313), FLOAT(-147.781982421875), FLOAT(259.43994140625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(138.46600341796875), FLOAT(0.0949999988079071), FLOAT(-146.28497314453125), FLOAT(206.68896484375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(137.61395263671875), FLOAT(0.047999992966651917), FLOAT(-147.85699462890625), FLOAT(359.89794921875)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(136.61199951171875), FLOAT(0.035999998450279236), FLOAT(-146.52294921875), FLOAT(149.001953125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(137.10296630859375), FLOAT(1.1710000038146973), FLOAT(-147.76300048828125), FLOAT(26.214996337890625)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(136.47998046875), FLOAT(0.052000001072883606), FLOAT(-148.63299560546875), FLOAT(32.25898742675781)])
    JumpWhenFalse("Loc_172", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(2), '<#E_E#M_2#B_0>', '<K>Quatre...?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6), INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', '<KR>Você está sofrendo algum tipo de interferência', INT(10), 'de onda orbal?'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_173')

    Label("Loc_172")

    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', '<K>Quatre...? Você tá tendo algum tipo de interferência?'])
    CallFunction("wait_prompt", [])

    Label("Loc_173")

    Command("Cmd_text_06", [INT(64), '<#E_0#M_0#B_0>', INT(11), INT(44906), 'Afirmativo. No entanto, o ruído da rede permanece em um', INT(10), 'nível quase imperceptível.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E[1]#M_0#B_0>', '<KR>A FIO tem razão. Não deveria ter efeito na nossa', INT(10), 'comunicação sendo tão baixo assim.'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvPhoneLookEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', '<KR>Ainda assim, o Hazel disse que a chamada caiu do nada.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>É. Tem algo cheirando mal nessa história toda. Sem', INT(10), 'dúvida nenhuma.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvBattleSE_20'])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.EvBattleSE_21'])
    CallFunction("wait", [FLOAT(1.5)])
    JumpWhenFalse("Loc_174", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(117.86099243164062), FLOAT(4.576999664306641), FLOAT(-143.86395263671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(123.68597412109375), FLOAT(4.704999923706055), FLOAT(-154.54998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(39.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(116.5989990234375), FLOAT(5.590000152587891), FLOAT(-144.64599609375), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '<K>Hmm? Que sons são esses...?'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_175')

    Label("Loc_174")

    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(117.86099243164062), FLOAT(4.576999664306641), FLOAT(-143.86395263671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(123.68597412109375), FLOAT(4.704999923706055), FLOAT(-154.54998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(39.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(116.5989990234375), FLOAT(5.590000152587891), FLOAT(-144.64599609375), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Hã? Que sons são esses...?'])
    CallFunction("wait_prompt", [])

    Label("Loc_175")

    Command("Cmd_text_06", [INT(2), '<#E_2#M_6#B_0>', '<KR>Barulho de espadas e artes orbais...! Está vindo do', INT(10), 'outro lado daquela colina!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', '<KR>Então é lá que eles estão. Devem estar só limpando', INT(10), 'a área. E não parece que estão apanhando', INT(10), 'nem nada.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(5.0), FLOAT(0.5)])
    CallFunction("wait", [INT(2)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0>', '<K>(É, não parece que estão em perigo.', INT(10), 'Mas mesmo assim...)'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-60.0), INT(2)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("terminate", [INT(65535), INT(246)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(137.678955078125), FLOAT(1.3959999084472656), FLOAT(-147.156982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.127998352050781), FLOAT(143.7769775390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.922999382019043), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(136.97296142578125), FLOAT(0.019999995827674866), FLOAT(-145.87799072265625), FLOAT(304.9119873046875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(138.5260009765625), FLOAT(0.023999996483325958), FLOAT(-146.84796142578125), FLOAT(291.73193359375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(138.36798095703125), FLOAT(0.035999998450279236), FLOAT(-147.7919921875), FLOAT(269.1749267578125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(138.23699951171875), FLOAT(0.07999998331069946), FLOAT(-145.58099365234375), FLOAT(285.4110107421875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(137.61700439453125), FLOAT(0.047999992966651917), FLOAT(-147.85198974609375), FLOAT(293.5609130859375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(136.22900390625), FLOAT(0.0559999942779541), FLOAT(-147.08197021484375), FLOAT(313.9219970703125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(137.4320068359375), FLOAT(1.1710000038146973), FLOAT(-148.44097900390625), FLOAT(328.969970703125)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(137.7760009765625), FLOAT(0.050999999046325684), FLOAT(-149.09197998046875), FLOAT(318.2958984375)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Bem, já viemos até aqui. É melhor dar um pulo lá', INT(10), 'e ver como eles estão.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B[7]>', 'Vamos atravessar e terminar logo esse bico.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', 'Certo!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(4), INT(65), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Vou precisar da sua ajuda também, XEROS!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(65), INT(2), 'AniEv82075', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_text_06", [INT(65), '<#E_0#M_0#B_0>', INT(11), INT(44900), 'AU!'])
    CallFunction("wait_prompt", [])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("terminate", [INT(65535), INT(246)])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x25739
    set_current_function("EV_01_05_03_END")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(139.13494873046875), UNDEF(0x0), FLOAT(0.03700000047683716), UNDEF(0x0), FLOAT(-149.125), UNDEF(0x0), FLOAT(283.284912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(-76.71499633789062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_05_03_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(139.13494873046875), FLOAT(0.03700000047683716), FLOAT(-149.125), FLOAT(283.284912109375)])
    CallFunction("camera_rotate", [FLOAT(5.0), FLOAT(-76.71499633789062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x257b1
    set_current_function("EV_01_06_00")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(211), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-153.490966796875), UNDEF(0x0), FLOAT(0.9179999828338623), UNDEF(0x0), FLOAT(-66.60897827148438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.528999328613281), UNDEF(0x0), FLOAT(49.56098937988281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.231999397277832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-151.76397705078125), UNDEF(0x0), FLOAT(-1.6129999160766602), UNDEF(0x0), FLOAT(-65.08297729492188), UNDEF(0x0), FLOAT(233.16998291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-150.92498779296875), UNDEF(0x0), FLOAT(-1.6289997100830078), UNDEF(0x0), FLOAT(-64.322998046875), UNDEF(0x0), FLOAT(232.98394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-151.125), UNDEF(0x0), FLOAT(-1.6180000305175781), UNDEF(0x0), FLOAT(-65.3079833984375), UNDEF(0x0), FLOAT(233.16400146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-152.34796142578125), UNDEF(0x0), FLOAT(-1.616999626159668), UNDEF(0x0), FLOAT(-64.2919921875), UNDEF(0x0), FLOAT(233.34100341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-151.56195068359375), UNDEF(0x0), FLOAT(-1.63100004196167), UNDEF(0x0), FLOAT(-64.03399658203125), UNDEF(0x0), FLOAT(232.989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-151.719970703125), UNDEF(0x0), FLOAT(-1.5989999771118164), UNDEF(0x0), FLOAT(-63.09199523925781), UNDEF(0x0), FLOAT(233.16900634765625), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-153.80999755859375), UNDEF(0x0), FLOAT(-1.6129999160766602), UNDEF(0x0), FLOAT(-66.61599731445312), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-152.970947265625), UNDEF(0x0), FLOAT(-1.6289997100830078), UNDEF(0x0), FLOAT(-65.85699462890625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-153.17095947265625), UNDEF(0x0), FLOAT(-1.6180000305175781), UNDEF(0x0), FLOAT(-66.84197998046875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-154.39398193359375), UNDEF(0x0), FLOAT(-1.616999626159668), UNDEF(0x0), FLOAT(-65.82598876953125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-153.60797119140625), UNDEF(0x0), FLOAT(-1.63100004196167), UNDEF(0x0), FLOAT(-65.5679931640625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-154.50994873046875), UNDEF(0x0), FLOAT(-1.6319999694824219), UNDEF(0x0), FLOAT(-65.10198974609375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-154.54498291015625), UNDEF(0x0), FLOAT(-2.471999168395996), UNDEF(0x0), FLOAT(-67.24697875976562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-147.91900634765625), UNDEF(0x0), FLOAT(5.319999694824219), UNDEF(0x0), FLOAT(-63.25099182128906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-154.0469970703125), UNDEF(0x0), FLOAT(-0.7339999675750732), UNDEF(0x0), FLOAT(-66.66497802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-149.29998779296875), UNDEF(0x0), FLOAT(-0.625999927520752), UNDEF(0x0), FLOAT(-65.87399291992188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-153.7879638671875), UNDEF(0x0), FLOAT(-0.1459999680519104), UNDEF(0x0), FLOAT(-67.64398193359375), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41145), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41146), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41218), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30941), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(1050), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41229), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(30942), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41145), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41146), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvBattleSE_20', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.EvBattleSE_21', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-153.73095703125), UNDEF(0x0), FLOAT(-0.20099997520446777), UNDEF(0x0), FLOAT(-66.78399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.618000030517578), UNDEF(0x0), FLOAT(-0.6629998683929443), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9010000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30943), UNDEF(0x0), 'Is that them?!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30944), UNDEF(0x0), "It sounds like they're struggling!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30945), UNDEF(0x0), "Yeah. Let's move!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_06_00

    CallFunction("EVENT_BEGIN", [INT(211)])
    CallFunction("camera_lookat", [FLOAT(-153.490966796875), FLOAT(0.9179999828338623), FLOAT(-66.60897827148438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.528999328613281), FLOAT(49.56098937988281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.231999397277832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_176", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_176")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_177", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_177")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    JumpWhenFalse("Loc_178", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_create", [INT(6), '', '', INT(0)])

    Label("Loc_178")

    JumpWhenFalse("Loc_179", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_179")

    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    JumpWhenFalse("Loc_180", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])

    Label("Loc_180")

    JumpWhenFalse("Loc_181", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_181")

    CallFunction("chr_set_flag", [INT(64), INT(8)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-151.76397705078125), FLOAT(-1.6129999160766602), FLOAT(-65.08297729492188), FLOAT(233.16998291015625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-150.92498779296875), FLOAT(-1.6289997100830078), FLOAT(-64.322998046875), FLOAT(232.98394775390625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-151.125), FLOAT(-1.6180000305175781), FLOAT(-65.3079833984375), FLOAT(233.16400146484375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-152.34796142578125), FLOAT(-1.616999626159668), FLOAT(-64.2919921875), FLOAT(233.34100341796875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-151.56195068359375), FLOAT(-1.63100004196167), FLOAT(-64.03399658203125), FLOAT(232.989990234375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-151.719970703125), FLOAT(-1.5989999771118164), FLOAT(-63.09199523925781), FLOAT(233.16900634765625)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_move_to", [INT(0), FLOAT(-153.80999755859375), FLOAT(-1.6129999160766602), FLOAT(-66.61599731445312), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-152.970947265625), FLOAT(-1.6289997100830078), FLOAT(-65.85699462890625), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-153.17095947265625), FLOAT(-1.6180000305175781), FLOAT(-66.84197998046875), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-154.39398193359375), FLOAT(-1.616999626159668), FLOAT(-65.82598876953125), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-153.60797119140625), FLOAT(-1.63100004196167), FLOAT(-65.5679931640625), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_move_to", [LoadVar("VAR_0"), FLOAT(-154.50994873046875), FLOAT(-1.6319999694824219), FLOAT(-65.10198974609375), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-154.54498291015625), FLOAT(-2.471999168395996), FLOAT(-67.24697875976562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-147.91900634765625), FLOAT(5.319999694824219), FLOAT(-63.25099182128906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-154.0469970703125), FLOAT(-0.7339999675750732), FLOAT(-66.66497802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-149.29998779296875), FLOAT(-0.625999927520752), FLOAT(-65.87399291992188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-153.7879638671875), FLOAT(-0.1459999680519104), FLOAT(-67.64398193359375), FLOAT(3.5), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-5.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41145), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41146), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(-12.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41218), FLOAT(-12.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_voice", [INT(65535), INT(30941), FLOAT(-6.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(1050), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41229), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("sound_play_voice", [INT(65535), INT(30942), FLOAT(-8.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-5.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41145), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41146), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(-12.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(22), INT(0), INT(-1)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvBattleSE_20'])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.EvBattleSE_21'])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-153.73095703125), FLOAT(-0.20099997520446777), FLOAT(-66.78399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.618000030517578), FLOAT(-0.6629998683929443), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9010000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', INT(11), INT(30943), 'São eles?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', INT(11), INT(30944), 'Parece que estão com problemas!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(30945), 'É. Vamos nessa!'])
    CallFunction("wait_prompt", [])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("terminate", [INT(65535), INT(246)])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x26812
    set_current_function("EV_01_06_00_END")
    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [INT(3627), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-154.39794921875), UNDEF(0x0), FLOAT(-1.610999584197998), UNDEF(0x0), FLOAT(-66.41998291015625), UNDEF(0x0), FLOAT(240.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.799999237060547), UNDEF(0x0), FLOAT(240.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_06_00_END

    CallFunction("set_flag", [INT(3627)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-154.39794921875), FLOAT(-1.610999584197998), FLOAT(-66.41998291015625), FLOAT(240.0)])
    CallFunction("camera_rotate", [FLOAT(5.799999237060547), FLOAT(240.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2689f
    set_current_function("EV_01_07_00_BTL_1")
    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(1050), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41122), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_BTL_1

    CallFunction("sound_play_se", [INT(1050), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(61015), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(2), INT(1), INT(2), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41122), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61015), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61015), INT(2), 'AniEvBtlDamage'])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("sound_play_se", [INT(41268), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61015), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61015), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26b5d
    set_current_function("EV_01_07_00_BTL_2")
    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41229), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(12104), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(61021), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61019), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61021), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_BTL_2

    CallFunction("sound_play_se", [INT(41229), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(12104), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(501), INT(61021), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.1999998092651367), INT(1), FLOAT(1.1999998092651367), FLOAT(0.6999998092651367), '', INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61016), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61016), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61019), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61019), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61021), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61021), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26e5d
    set_current_function("EV_01_07_00_BTL_3")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(-264.5880126953125), UNDEF(0x0), FLOAT(-1.1079998016357422), UNDEF(0x0), FLOAT(-74.0269775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61018), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61022), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61018), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61022), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_BTL_3

    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(502), FLOAT(-264.5880126953125), FLOAT(-1.1079998016357422), FLOAT(-74.0269775390625), INT(0), INT(0), INT(0), FLOAT(1.1999998092651367), INT(1), FLOAT(1.1999998092651367), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61017), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61017), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61018), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61018), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61020), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61020), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61022), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61020), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61017), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61017), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61018), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61018), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61020), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61020), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(-2), INT(61022), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61020), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27433
    set_current_function("EV_01_07_00_VAN_ATK")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-252.0799560546875), UNDEF(0x0), FLOAT(-0.8559999465942383), UNDEF(0x0), FLOAT(-64.197998046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-252.0799560546875), UNDEF(0x0), FLOAT(-0.8559999465942383), UNDEF(0x0), FLOAT(-64.197998046875), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(9.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.05499999225139618), UNDEF(0x0), FLOAT(1.3739995956420898), UNDEF(0x0), FLOAT(0.31599998474121094), UNDEF(0x0), FLOAT(-9.64999771118164), UNDEF(0x0), FLOAT(-22.201995849609375), UNDEF(0x0), FLOAT(150.260986328125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(4), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61021), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(61021), UNDEF(0x0), FLOAT(-255.44696044921875), UNDEF(0x0), FLOAT(-0.9879999160766602), UNDEF(0x0), FLOAT(-60.24800109863281), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(61021), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(197.1629638671875), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-252.06396484375), UNDEF(0x0), FLOAT(-0.8559999465942383), UNDEF(0x0), FLOAT(-65.00198364257812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41051), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(1.2119998931884766), UNDEF(0x0), FLOAT(-0.035999998450279236), UNDEF(0x0), FLOAT(2.7139997482299805), UNDEF(0x0), FLOAT(-1.4379997253417969), UNDEF(0x0), FLOAT(-130.99798583984375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(61016), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0)],
    )

#Instructions EV_01_07_00_VAN_ATK

    CallFunction("chr_move_to", [INT(0), FLOAT(-252.0799560546875), FLOAT(-0.8559999465942383), FLOAT(-64.197998046875), multiply(FLOAT(4.0), FLOAT(1.3999996185302734)), INT(3), INT(0)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_stop_move", [INT(0), FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvJumpAttack', INT(-1), FLOAT(1.0999999046325684)])
    CallFunction("chr_jump_to", [INT(0), FLOAT(-252.0799560546875), FLOAT(-0.8559999465942383), FLOAT(-64.197998046875), FLOAT(0.19999998807907104), FLOAT(9.799999237060547), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(0), INT(16), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(-2), INT(0), FLOAT(-0.05499999225139618), FLOAT(1.3739995956420898), FLOAT(0.31599998474121094), FLOAT(-9.64999771118164), FLOAT(-22.201995849609375), FLOAT(150.260986328125), INT(4), INT(4), INT(4), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(0), INT(20), INT(0)])
    Command("SetAnimation", [INT(61021), INT(2), 'AniEvBtlDamage'])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3), INT(-2), INT(61021), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("chr_move_to", [INT(61021), FLOAT(-255.44696044921875), FLOAT(-0.9879999160766602), FLOAT(-60.24800109863281), FLOAT(15.0), INT(0), INT(1024)])
    CallFunction("chr_set_move_easing", [INT(61021), FLOAT(0.09999999403953552), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvFattackCharge'])
    CallFunction("chr_turn_to", [INT(0), FLOAT(197.1629638671875), FLOAT(230.0), INT(2), INT(3)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-252.06396484375), FLOAT(-0.8559999465942383), FLOAT(-65.00198364257812), FLOAT(1.0), INT(0), INT(64)])
    CallFunction("chr_wait_animeclip_frame", [INT(0), INT(18), INT(0)])
    CallFunction("sound_play_se", [INT(41051), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3010), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(0), FLOAT(-0.05399999022483826), FLOAT(1.2119998931884766), FLOAT(-0.035999998450279236), FLOAT(2.7139997482299805), FLOAT(-1.4379997253417969), FLOAT(-130.99798583984375), FLOAT(5.0), FLOAT(5.0), FLOAT(5.0), '', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(0), INT(20), INT(0)])
    CallFunction("chr_stop_turn", [INT(61016)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3), INT(-2), INT(61016), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61016), INT(2), 'AniEvBtlKnockDown'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27992
    set_current_function("EV_01_07_00_AARON_ATK")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-258.1409912109375), UNDEF(0x0), FLOAT(-0.8149998188018799), UNDEF(0x0), FLOAT(-74.88198852539062), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(9.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-258.1409912109375), UNDEF(0x0), FLOAT(-0.8190000057220459), UNDEF(0x0), FLOAT(-74.88198852539062), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(-0.05499999225139618), UNDEF(0x0), FLOAT(1.0739998817443848), UNDEF(0x0), FLOAT(0.31599998474121094), UNDEF(0x0), FLOAT(-9.64999771118164), UNDEF(0x0), FLOAT(-22.201995849609375), UNDEF(0x0), FLOAT(150.260986328125), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0), FLOAT(-263.6539306640625), UNDEF(0x0), FLOAT(-0.9739999771118164), UNDEF(0x0), FLOAT(-72.76699829101562), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(271.9869384765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-262.64892578125), UNDEF(0x0), FLOAT(-0.7259998321533203), UNDEF(0x0), FLOAT(-74.72598266601562), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41051), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.26999998092651367), UNDEF(0x0), FLOAT(2.7139997482299805), UNDEF(0x0), FLOAT(-1.4379997253417969), UNDEF(0x0), FLOAT(-140.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.26999998092651367), UNDEF(0x0), FLOAT(2.7139997482299805), UNDEF(0x0), FLOAT(-1.4379997253417969), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61022), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0), FLOAT(-265.489990234375), UNDEF(0x0), FLOAT(-0.9729998111724854), UNDEF(0x0), FLOAT(-71.92098999023438), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(61022), UNDEF(0x0), FLOAT(-267.3619384765625), UNDEF(0x0), FLOAT(-0.9489998817443848), UNDEF(0x0), FLOAT(-76.1619873046875), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(61022), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_AARON_ATK

    Command("SetAnimation", [INT(3), INT(2), 'AniEvJumpAttack'])
    CallFunction("chr_jump_to", [INT(3), FLOAT(-258.1409912109375), FLOAT(-0.8149998188018799), FLOAT(-74.88198852539062), FLOAT(0.2999999523162842), FLOAT(9.799999237060547), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(7), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3006), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(3), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'LeftHand_Point', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3006), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(3), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', INT(3)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-258.1409912109375), FLOAT(-0.8190000057220459), FLOAT(-74.88198852539062), FLOAT(30.0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(11), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(3), FLOAT(-0.05499999225139618), FLOAT(1.0739998817443848), FLOAT(0.31599998474121094), FLOAT(-9.64999771118164), FLOAT(-22.201995849609375), FLOAT(150.260986328125), FLOAT(4.5), FLOAT(4.5), FLOAT(4.5), 'Game_Point', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(13), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3), INT(-2), INT(61017), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61017), INT(2), 'AniEvBtlDamage'])
    CallFunction("chr_move_to", [INT(61017), FLOAT(-263.6539306640625), FLOAT(-0.9739999771118164), FLOAT(-72.76699829101562), FLOAT(15.0), INT(0), INT(1024)])
    CallFunction("chr_set_move_easing", [INT(61017), FLOAT(0.09999999403953552), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(271.9869384765625), FLOAT(170.0), INT(2), INT(3)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvFattackCharge'])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(11), INT(0)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-262.64892578125), FLOAT(-0.7259998321533203), FLOAT(-74.72598266601562), FLOAT(15.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(3), FLOAT(0.04999999701976776), FLOAT(0.04999999701976776)])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(14), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3012), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(3), FLOAT(-0.19999998807907104), INT(0), FLOAT(0.6999998092651367), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(15), INT(0)])
    CallFunction("sound_play_se", [INT(41051), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3011), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(3), FLOAT(-0.05399999022483826), FLOAT(0.7999999523162842), FLOAT(0.26999998092651367), FLOAT(2.7139997482299805), FLOAT(-1.4379997253417969), FLOAT(-140.0), INT(5), INT(5), INT(5), '', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3011), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(3), FLOAT(-0.05399999022483826), FLOAT(0.7999999523162842), FLOAT(0.26999998092651367), FLOAT(2.7139997482299805), FLOAT(-1.4379997253417969), FLOAT(-40.0), INT(5), INT(5), INT(5), '', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(3), INT(17), INT(0)])
    Command("SetAnimation", [INT(61017), INT(2), 'AniEvBtlDamage'])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3), INT(-2), INT(61017), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61022), INT(2), 'AniEvBtlDamage'])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3), INT(-2), INT(61022), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("chr_move_to", [INT(61017), FLOAT(-265.489990234375), FLOAT(-0.9729998111724854), FLOAT(-71.92098999023438), FLOAT(15.0), INT(0), INT(1024)])
    CallFunction("chr_move_to", [INT(61022), FLOAT(-267.3619384765625), FLOAT(-0.9489998817443848), FLOAT(-76.1619873046875), FLOAT(15.0), INT(0), INT(1024)])
    CallFunction("chr_set_move_easing", [INT(61017), FLOAT(0.09999999403953552), FLOAT(0.5)])
    CallFunction("chr_set_move_easing", [INT(61022), FLOAT(0.09999999403953552), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2824d
    set_current_function("EV_01_07_00_BERGARD_ATK")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-251.0799560546875), UNDEF(0x0), FLOAT(-1.0989999771118164), UNDEF(0x0), FLOAT(-72.49398803710938), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(9.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-248.75299072265625), UNDEF(0x0), FLOAT(-1.0469999313354492), UNDEF(0x0), FLOAT(-73.6669921875), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(9.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_BERGARD_ATK

    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlFrontStep'])
    CallFunction("chr_jump_to", [INT(5), FLOAT(-251.0799560546875), FLOAT(-1.0989999771118164), FLOAT(-72.49398803710938), FLOAT(0.19999998807907104), FLOAT(9.799999237060547), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), INT(0)])
    CallFunction("chr_wait_move", [INT(5)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvFattackCharge'])
    CallFunction("effect_play", [INT(65535), INT(3008), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(5), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(5), INT(17), INT(0)])
    CallFunction("chr_move_forward", [INT(5), FLOAT(1.0), FLOAT(40.0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(5), INT(18), INT(0)])
    CallFunction("sound_play_se", [INT(41126), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3009), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(-2), INT(5), FLOAT(-0.05399999022483826), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), INT(0), INT(180), INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), '', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(5), INT(18), INT(0)])
    CallFunction("chr_stop_turn", [INT(61015)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61015), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61015), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlBackStep'])
    CallFunction("chr_jump_to", [INT(5), FLOAT(-248.75299072265625), FLOAT(-1.0469999313354492), FLOAT(-73.6669921875), FLOAT(0.19999998807907104), FLOAT(9.799999237060547), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28631
    set_current_function("EV_01_07_00_RISETTE_ATK")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-251.0799560546875), UNDEF(0x0), FLOAT(-1.0959997177124023), UNDEF(0x0), FLOAT(-72.49398803710938), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(9.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(30), UNDEF(0x0), INT(65), UNDEF(0x0), INT(4), UNDEF(0x0), INT(4), UNDEF(0x0), INT(4), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), 'effect_point1', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-248.75299072265625), UNDEF(0x0), FLOAT(-1.0469999313354492), UNDEF(0x0), FLOAT(-73.6669921875), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(14.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_RISETTE_ATK

    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlFrontStep'])
    CallFunction("chr_jump_to", [INT(6), FLOAT(-251.0799560546875), FLOAT(-1.0959997177124023), FLOAT(-72.49398803710938), FLOAT(0.19999998807907104), FLOAT(9.799999237060547), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), INT(0)])
    CallFunction("chr_wait_move", [INT(6)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvFattack2'])
    CallFunction("chr_wait_animeclip_frame", [INT(6), INT(4), INT(0)])
    CallFunction("chr_move_forward", [INT(6), FLOAT(2.0), INT(6), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41173), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3013), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(6), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'LeftHand_Point', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3014), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(6), INT(0), FLOAT(2.1999998092651367), INT(0), INT(10), INT(30), INT(65), INT(4), INT(4), INT(4), '', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(6), INT(6), INT(0)])
    CallFunction("chr_stop_turn", [INT(61015)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3), INT(-2), INT(61015), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    Command("SetAnimation", [INT(61015), INT(2), 'AniEvBtlDamage', INT(-1), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(6), INT(13), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3015), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_equip", [INT(65535), INT(-2), INT(6), INT(10), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), 'effect_point1', INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(6), INT(14), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(2), INT(-2), INT(61015), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlBackStep', FLOAT(0.2999999523162842)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(6), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_jump_to", [INT(6), FLOAT(-248.75299072265625), FLOAT(-1.0469999313354492), FLOAT(-73.6669921875), FLOAT(0.19999998807907104), FLOAT(14.799999237060547), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28b7d
    set_current_function("EV_01_07_00")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(212), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-261.2889404296875), UNDEF(0x0), FLOAT(0.4229999780654907), UNDEF(0x0), FLOAT(-67.29299926757812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.884998321533203), UNDEF(0x0), FLOAT(142.7779541015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.754999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evgun001', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle/mgmi00_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'battle/mgwi01_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle/mgwi01_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'battle/atk_chr0000_4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'battle/atk_chr0002_9', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'battle/atk_chr0002_5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'battle/atk_chr0006_5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'battle/atk_chr0006_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), 'battle/atk_chr0000_6', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'battle/atk_chr0002_6', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'battle/atk_chr0002_7', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), 'battle/atk_chr5005_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), 'battle/atk_chr5005_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), 'battle/atk_chr5005_4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61016), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61018), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61019), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61020), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61021), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(61022), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0060', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30000', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0223', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30020', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#L[3]#l[4]#G[3]#g[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61020), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-239.1259765625), UNDEF(0x0), FLOAT(-0.6409997940063477), UNDEF(0x0), FLOAT(-74.38400268554688), UNDEF(0x0), FLOAT(305.928955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-249.73199462890625), UNDEF(0x0), FLOAT(-0.6979999542236328), UNDEF(0x0), FLOAT(-77.7559814453125), UNDEF(0x0), FLOAT(288.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-245.5369873046875), UNDEF(0x0), FLOAT(-0.6840000152587891), UNDEF(0x0), FLOAT(-75.28900146484375), UNDEF(0x0), FLOAT(296.763916015625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-241.89898681640625), UNDEF(0x0), FLOAT(-0.6909999847412109), UNDEF(0x0), FLOAT(-69.92098999023438), UNDEF(0x0), FLOAT(303.1439208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-256.1109619140625), UNDEF(0x0), FLOAT(-0.7159998416900635), UNDEF(0x0), FLOAT(-80.89297485351562), UNDEF(0x0), FLOAT(358.3489990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-257.659912109375), UNDEF(0x0), FLOAT(-0.7219998836517334), UNDEF(0x0), FLOAT(-81.21499633789062), UNDEF(0x0), FLOAT(307.5069580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-263.1439208984375), UNDEF(0x0), FLOAT(-1.066999912261963), UNDEF(0x0), FLOAT(-65.39700317382812), UNDEF(0x0), FLOAT(121.573974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-263.9639892578125), UNDEF(0x0), FLOAT(-1.066999912261963), UNDEF(0x0), FLOAT(-66.14700317382812), UNDEF(0x0), FLOAT(123.12100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0), FLOAT(-252.885986328125), UNDEF(0x0), FLOAT(-0.7559998035430908), UNDEF(0x0), FLOAT(-71.79098510742188), UNDEF(0x0), FLOAT(298.9569091796875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61016), UNDEF(0x0), FLOAT(-252.6939697265625), UNDEF(0x0), FLOAT(-0.8239998817443848), UNDEF(0x0), FLOAT(-66.84597778320312), UNDEF(0x0), FLOAT(277.0909423828125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0), FLOAT(-260.10498046875), UNDEF(0x0), FLOAT(-0.8799998760223389), UNDEF(0x0), FLOAT(-73.63400268554688), UNDEF(0x0), FLOAT(341.1029052734375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61018), UNDEF(0x0), FLOAT(-267.544921875), UNDEF(0x0), FLOAT(-1.0409998893737793), UNDEF(0x0), FLOAT(-71.40499877929688), UNDEF(0x0), FLOAT(37.36399841308594), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61019), UNDEF(0x0), FLOAT(-257.6949462890625), UNDEF(0x0), FLOAT(-1.0239996910095215), UNDEF(0x0), FLOAT(-61.207000732421875), UNDEF(0x0), FLOAT(236.281005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61020), UNDEF(0x0), FLOAT(-271.823974609375), UNDEF(0x0), FLOAT(-1.0869998931884766), UNDEF(0x0), FLOAT(-71.02999877929688), UNDEF(0x0), FLOAT(59.1719970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61021), UNDEF(0x0), FLOAT(-253.56500244140625), UNDEF(0x0), FLOAT(-0.9010000228881836), UNDEF(0x0), FLOAT(-62.96099853515625), UNDEF(0x0), FLOAT(244.28399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61022), UNDEF(0x0), FLOAT(-264.8519287109375), UNDEF(0x0), FLOAT(-0.9489998817443848), UNDEF(0x0), FLOAT(-75.73199462890625), UNDEF(0x0), FLOAT(8.342998504638672), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-260.56298828125), UNDEF(0x0), FLOAT(0.5169999599456787), UNDEF(0x0), FLOAT(-67.31597900390625), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.713996887207031), UNDEF(0x0), FLOAT(138.053955078125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.093999862670898), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0), FLOAT(-255.4639892578125), UNDEF(0x0), FLOAT(-0.8289999961853027), UNDEF(0x0), FLOAT(-70.364990234375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvMonFoot01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41110), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-257.469970703125), UNDEF(0x0), FLOAT(0.9759998321533203), UNDEF(0x0), FLOAT(-69.6829833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.125), UNDEF(0x0), FLOAT(94.09799194335938), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.01099967956543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-257.44189453125), UNDEF(0x0), FLOAT(0.7929999828338623), UNDEF(0x0), FLOAT(-69.74600219726562), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.805000305175781), UNDEF(0x0), FLOAT(97.45797729492188), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.302000045776367), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'bvis3_m3012', UNDEF(0x0)],
    )

    add_struct(
	id = 191,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.617919921875), UNDEF(0x0), FLOAT(0.38099992275238037), UNDEF(0x0), FLOAT(-65.89700317382812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.875), UNDEF(0x0), FLOAT(-147.1820068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8379998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#L[3]#l[4]#G[3]#g[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30946), UNDEF(0x0), '*pant* *pant* A-Alvis!', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#L[3]#l[330]#G[3]#g[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(61021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30947), UNDEF(0x0), 'How did this thing manage to get the upper hand?!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(5258), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.2169189453125), UNDEF(0x0), FLOAT(0.3179999589920044), UNDEF(0x0), FLOAT(-65.44000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.875), UNDEF(0x0), FLOAT(32.417999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.115999221801758), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30948), UNDEF(0x0), "I'll draw the big guy's attention, leaving our ten", UNDEF(0x0), INT(10), UNDEF(0x0), "o'clock clear. That'll give you a window to escape!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30949), UNDEF(0x0), "What? No! I'm not gonna leave you, Alvis!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.1510009765625), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0), FLOAT(-65.53799438476562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.395000457763672), UNDEF(0x0), FLOAT(-76.62197875976562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.184000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.1400146484375), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0), FLOAT(-65.49398803710938), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30950), UNDEF(0x0), "Sorry, but I'm pulling the B-rank card and saying", UNDEF(0x0), INT(10), UNDEF(0x0), "that's an order. Don't worry, I'll find my way out of", UNDEF(0x0), INT(10), UNDEF(0x0), 'this, one way or another.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(61015), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30951), UNDEF(0x0), 'But just in case, I need you to get to someplace clear', UNDEF(0x0), INT(10), UNDEF(0x0), "of the interference and call for backup. I'm counting", UNDEF(0x0), INT(10), UNDEF(0x0), 'on you, Regina.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.9669189453125), UNDEF(0x0), FLOAT(0.38499999046325684), UNDEF(0x0), FLOAT(-66.00497436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0850000381469727), UNDEF(0x0), FLOAT(-111.82199096679688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9730000495910645), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E[I#100w8[autoE8]]#M[6#100w2[autoM2]]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30952), UNDEF(0x0), 'U-Understood!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Van's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30953), UNDEF(0x0), 'Someone call for pest control?!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-260.097900390625), UNDEF(0x0), FLOAT(0.007999997586011887), UNDEF(0x0), FLOAT(-71.0889892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-264.8330078125), UNDEF(0x0), FLOAT(0.7969999313354492), UNDEF(0x0), FLOAT(-80.40899658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-258.94189453125), UNDEF(0x0), FLOAT(0.8369998931884766), UNDEF(0x0), FLOAT(-71.76998901367188), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-263.1439208984375), UNDEF(0x0), FLOAT(-1.066999912261963), UNDEF(0x0), FLOAT(-65.39700317382812), UNDEF(0x0), FLOAT(95.94598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_BTL_1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(61016), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_BTL_2', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(61017), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_BTL_3', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0), FLOAT(112.47598266601562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-253.844970703125), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(-70.70797729492188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.71099853515625), UNDEF(0x0), FLOAT(-78.11898803710938), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.104999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-253.38494873046875), UNDEF(0x0), FLOAT(1.0339999198913574), UNDEF(0x0), FLOAT(-71.33297729492188), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.390998840332031), UNDEF(0x0), FLOAT(-80.55899047851562), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.147998809814453), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61016), UNDEF(0x0), FLOAT(109.54498291015625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61019), UNDEF(0x0), FLOAT(132.74200439453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61021), UNDEF(0x0), FLOAT(158.3289794921875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61017), UNDEF(0x0), FLOAT(108.78997802734375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61018), UNDEF(0x0), FLOAT(123.75799560546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61020), UNDEF(0x0), FLOAT(109.3280029296875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61022), UNDEF(0x0), FLOAT(96.427001953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_AARON_ATK', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_BERGARD_ATK', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_RISETTE_ATK', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_01_07_00_VAN_ATK', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(12104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-259.825927734375), UNDEF(0x0), FLOAT(0.3049999475479126), UNDEF(0x0), FLOAT(-65.49099731445312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.309999942779541), UNDEF(0x0), FLOAT(95.94998168945312), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.508998870849609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.681999206542969), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61016), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.5169677734375), UNDEF(0x0), FLOAT(0.3559999465942383), UNDEF(0x0), FLOAT(-65.72897338867188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8899998664855957), UNDEF(0x0), FLOAT(-109.64999389648438), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8519997596740723), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(61015), UNDEF(0x0), FLOAT(-255.4639892578125), UNDEF(0x0), FLOAT(-0.8289999961853027), UNDEF(0x0), FLOAT(-70.364990234375), UNDEF(0x0), FLOAT(112.47598266601562), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30954), UNDEF(0x0), "It's Arkride Solutions!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDownEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30955), UNDEF(0x0), 'Wh-What are you doing here?!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-262.0869140625), UNDEF(0x0), FLOAT(-1.126999855041504), UNDEF(0x0), FLOAT(-64.46600341796875), UNDEF(0x0), FLOAT(129.4549560546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-252.09295654296875), UNDEF(0x0), FLOAT(-0.10400000214576721), UNDEF(0x0), FLOAT(-67.74398803710938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.479999542236328), UNDEF(0x0), FLOAT(-79.50900268554688), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61019), UNDEF(0x0), FLOAT(227.197998046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61021), UNDEF(0x0), FLOAT(236.55096435546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-257.06201171875), UNDEF(0x0), FLOAT(-0.8909997940063477), UNDEF(0x0), FLOAT(-78.3280029296875), UNDEF(0x0), FLOAT(21.37999725341797), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-258.6099853515625), UNDEF(0x0), FLOAT(-0.7760000228881836), UNDEF(0x0), FLOAT(-78.64999389648438), UNDEF(0x0), FLOAT(330.9349365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(61015), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30956), UNDEF(0x0), 'Hazel asked us to come check on you. We can take', UNDEF(0x0), INT(10), UNDEF(0x0), 'over from here!', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(61016), UNDEF(0x0), FLOAT(282.3779296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-261.242919921875), UNDEF(0x0), FLOAT(0.1369999647140503), UNDEF(0x0), FLOAT(-73.14498901367188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.229999542236328), UNDEF(0x0), FLOAT(160.3499755859375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.81399917602539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-263.1439208984375), UNDEF(0x0), FLOAT(-1.066999912261963), UNDEF(0x0), FLOAT(-65.39700317382812), UNDEF(0x0), FLOAT(117.22000122070312), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5258), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(330.9349365234375), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30957), UNDEF(0x0), 'Come over to the rear line and leave the rest to us!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-263.8369140625), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), FLOAT(-66.06900024414062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-264.595947265625), UNDEF(0x0), FLOAT(0.4249999523162842), UNDEF(0x0), FLOAT(-67.59698486328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30958), UNDEF(0x0), "O-Okay! But I'll still be providing support from", UNDEF(0x0), INT(10), UNDEF(0x0), 'there!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(5258), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30020r', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-258.8509521484375), UNDEF(0x0), FLOAT(-0.560999870300293), UNDEF(0x0), FLOAT(-79.0419921875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-262.9049072265625), UNDEF(0x0), FLOAT(0.27799999713897705), UNDEF(0x0), FLOAT(-65.49798583984375), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(11008), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.34999990463256836), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(11009), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-262.5999755859375), UNDEF(0x0), FLOAT(0.3309999704360962), UNDEF(0x0), FLOAT(-64.95599365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.857999801635742), UNDEF(0x0), FLOAT(-112.8809814453125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.685999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8229999542236328), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30020', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-260.27099609375), UNDEF(0x0), FLOAT(-0.7999999523162842), UNDEF(0x0), FLOAT(-78.91799926757812), UNDEF(0x0), FLOAT(329.6749267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(61015), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30959), UNDEF(0x0), "Can't believe I'm saying this, but I appreciate the", UNDEF(0x0), INT(10), UNDEF(0x0), "backup! Don't drop your guard, though—something's", UNDEF(0x0), INT(10), UNDEF(0x0), 'strange with this monster!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30960), UNDEF(0x0), "Thanks for the heads up. Nice to finally be fightin'", UNDEF(0x0), INT(10), UNDEF(0x0), "side by side for once. Let's do this, Alvis!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-257.1409912109375), UNDEF(0x0), FLOAT(0.3049999475479126), UNDEF(0x0), FLOAT(-78.32699584960938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.217998504638672), UNDEF(0x0), FLOAT(-140.720947265625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0260000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1539998054504395), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30961), UNDEF(0x0), 'One large and seven medium-sized targets. Ready', UNDEF(0x0), INT(10), UNDEF(0x0), 'to engage!', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-253.26495361328125), UNDEF(0x0), FLOAT(1.1489996910095215), UNDEF(0x0), FLOAT(-70.9229736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.621997833251953), UNDEF(0x0), FLOAT(-79.760986328125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.114999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-253.30096435546875), UNDEF(0x0), FLOAT(1.0439996719360352), UNDEF(0x0), FLOAT(-70.91299438476562), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.621997833251953), UNDEF(0x0), FLOAT(-79.760986328125), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.4720001220703125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(61015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAttack4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvMonApl01', UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41110), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_07_00

    CallFunction("EVENT_BEGIN", [INT(212)])
    CallFunction("camera_lookat", [FLOAT(-261.2889404296875), FLOAT(0.4229999780654907), FLOAT(-67.29299926757812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.884998321533203), FLOAT(142.7779541015625), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.754999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_182", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_182")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_183", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_183")

    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evgun001', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle/mgmi00_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'battle/mgwi01_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle/mgwi01_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'battle/atk_chr0000_4', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'battle/atk_chr0002_9', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'battle/atk_chr0002_5', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'battle/atk_chr0006_5', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'battle/atk_chr0006_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3010), 'battle/atk_chr0000_6', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'battle/atk_chr0002_6', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'battle/atk_chr0002_7', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3013), 'battle/atk_chr5005_0', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3014), 'battle/atk_chr5005_1', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3015), 'battle/atk_chr5005_4', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    JumpWhenFalse("Loc_184", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_create", [INT(6), '', '', INT(0)])

    Label("Loc_184")

    JumpWhenFalse("Loc_185", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_185")

    CallFunction("chr_create", [INT(106), '', '', INT(0)])
    CallFunction("chr_create", [INT(5258), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    JumpWhenFalse("Loc_186", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])

    Label("Loc_186")

    JumpWhenFalse("Loc_187", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_187")

    CallFunction("event_entry_chr", [INT(106), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5258), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61015), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61016), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61017), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61018), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61019), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61020), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61021), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(61022), INT(0), INT(0)])
    CallFunction("CHR_SETARM", [INT(0), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(1), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(2), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(4), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(3), INT(0), FLOAT(1.0)])
    JumpWhenFalse("Loc_188", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("CHR_SETARM", [INT(6), INT(0), FLOAT(1.0)])

    Label("Loc_188")

    JumpWhenFalse("Loc_189", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("CHR_SETARM", [INT(5), INT(0), FLOAT(1.0)])

    Label("Loc_189")

    Command("SetAnimation", [INT(106), INT(3), 'AniAttachEqu0060'])
    Command("SetAnimation", [INT(106), INT(2), 'AniEv30000', INT(0)])
    Command("SetAnimation", [INT(5258), INT(3), 'AniAttachEqu0223'])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEv30020', INT(0)])
    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#L[3]#l[4]#G[3]#g[3]#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(61015), INT(16)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_2#M_2#B_0'])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(1)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [LoadVar("VAR_0")])
    Command("SetAnimation", [INT(61015), INT(3), 'AniEFactor', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [INT(61017), INT(3), 'AniEFactor', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [INT(61020), INT(3), 'AniEFactor', INT(-1), INT(1), INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-239.1259765625), FLOAT(-0.6409997940063477), FLOAT(-74.38400268554688), FLOAT(305.928955078125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-249.73199462890625), FLOAT(-0.6979999542236328), FLOAT(-77.7559814453125), FLOAT(288.865966796875)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-245.5369873046875), FLOAT(-0.6840000152587891), FLOAT(-75.28900146484375), FLOAT(296.763916015625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-241.89898681640625), FLOAT(-0.6909999847412109), FLOAT(-69.92098999023438), FLOAT(303.1439208984375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-256.1109619140625), FLOAT(-0.7159998416900635), FLOAT(-80.89297485351562), FLOAT(358.3489990234375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-257.659912109375), FLOAT(-0.7219998836517334), FLOAT(-81.21499633789062), FLOAT(307.5069580078125)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-263.1439208984375), FLOAT(-1.066999912261963), FLOAT(-65.39700317382812), FLOAT(121.573974609375)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-263.9639892578125), FLOAT(-1.066999912261963), FLOAT(-66.14700317382812), FLOAT(123.12100219726562)])
    CallFunction("chr_set_pos", [INT(61015), FLOAT(-252.885986328125), FLOAT(-0.7559998035430908), FLOAT(-71.79098510742188), FLOAT(298.9569091796875)])
    CallFunction("chr_set_pos", [INT(61016), FLOAT(-252.6939697265625), FLOAT(-0.8239998817443848), FLOAT(-66.84597778320312), FLOAT(277.0909423828125)])
    CallFunction("chr_set_pos", [INT(61017), FLOAT(-260.10498046875), FLOAT(-0.8799998760223389), FLOAT(-73.63400268554688), FLOAT(341.1029052734375)])
    CallFunction("chr_set_pos", [INT(61018), FLOAT(-267.544921875), FLOAT(-1.0409998893737793), FLOAT(-71.40499877929688), FLOAT(37.36399841308594)])
    CallFunction("chr_set_pos", [INT(61019), FLOAT(-257.6949462890625), FLOAT(-1.0239996910095215), FLOAT(-61.207000732421875), FLOAT(236.281005859375)])
    CallFunction("chr_set_pos", [INT(61020), FLOAT(-271.823974609375), FLOAT(-1.0869998931884766), FLOAT(-71.02999877929688), FLOAT(59.1719970703125)])
    CallFunction("chr_set_pos", [INT(61021), FLOAT(-253.56500244140625), FLOAT(-0.9010000228881836), FLOAT(-62.96099853515625), FLOAT(244.28399658203125)])
    CallFunction("chr_set_pos", [INT(61022), FLOAT(-264.8519287109375), FLOAT(-0.9489998817443848), FLOAT(-75.73199462890625), FLOAT(8.342998504638672)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(106), INT(61015), INT(0)])
    CallFunction("chr_look_chr", [INT(5258), INT(61015), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(61015), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-260.56298828125), FLOAT(0.5169999599456787), FLOAT(-67.31597900390625), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.713996887207031), FLOAT(138.053955078125), FLOAT(3.0), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.093999862670898), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(61015), FLOAT(-255.4639892578125), FLOAT(-0.8289999961853027), FLOAT(-70.364990234375), FLOAT(2.0), INT(1), INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvMonFoot01'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("sound_stop_bgm", [INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41110), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_battle_bgmset", [INT(20), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-257.469970703125), FLOAT(0.9759998321533203), FLOAT(-69.6829833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.125), FLOAT(94.09799194335938), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.01099967956543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-257.44189453125), FLOAT(0.7929999828338623), FLOAT(-69.74600219726562), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.805000305175781), FLOAT(97.45797729492188), FLOAT(3.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.302000045776367), INT(10), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_boss_name_visual", [INT(0), 'bvis3_m3012', INT(0), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-263.617919921875), FLOAT(0.38099992275238037), FLOAT(-65.89700317382812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.875), FLOAT(-147.1820068359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8379998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5258), '<#L[3]#l[4]#G[3]#g[3]#M_2#B_0>', INT(11), INT(30946), '*uff* *uff* A-Alvis!'])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(5258), '#L[3]#l[330]#G[3]#g[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(5258), INT(106), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(106), INT(61021), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(106), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(30947), 'Como essa coisa conseguiu levar a melhor?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(106), '#E[7]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(106), INT(5258), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(106), FLOAT(0.19999998807907104), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-263.2169189453125), FLOAT(0.3179999589920044), FLOAT(-65.44000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.875), FLOAT(32.417999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.115999221801758), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(106), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(30948), 'Vou atrair a atenção do grandalhão, deixando as dez', INT(10), 'horas livre. Isso vai te dar uma brecha pra escapar!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5258), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(30949), 'O quê? Não! Eu não vou te deixar, Alvis!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-263.1510009765625), FLOAT(0.3700000047683716), FLOAT(-65.53799438476562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.395000457763672), FLOAT(-76.62197875976562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.184000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-263.1400146484375), FLOAT(0.3700000047683716), FLOAT(-65.49398803710938), INT(6), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(106), '<#E_2#M_0#B_0>', INT(11), INT(30950), 'Desculpe, mas estou usando a carteirada de rank B e dizendo', INT(10), 'que é uma ordem. Não se preocupe, vou dar um jeito de sair', INT(10), 'dessa, de um jeito ou de outro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(106), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(106), INT(61015), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(106), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(106), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(30951), 'Mas só por garantia, preciso que vá para algum lugar livre', INT(10), 'da interferência e chame reforços. Conto', INT(10), 'com você, Regina.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-263.9669189453125), FLOAT(0.38499999046325684), FLOAT(-66.00497436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.0850000381469727), FLOAT(-111.82199096679688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9730000495910645), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5258), '<#E[I#100w8[autoE8]]#M[6#100w2[autoM2]]#B_0>', INT(11), INT(30952), 'E-Entendido!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [LoadVar("VAR_0")])
    CallFunction("chr_set_display_name", [INT(0), 'Voz do Van'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(30953), 'Alguém chamou o controle de pragas?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(0), ''])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-260.097900390625), FLOAT(0.007999997586011887), FLOAT(-71.0889892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-264.8330078125), FLOAT(0.7969999313354492), FLOAT(-80.40899658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-258.94189453125), FLOAT(0.8369998931884766), FLOAT(-71.76998901367188), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-263.1439208984375), FLOAT(-1.066999912261963), FLOAT(-65.39700317382812), FLOAT(95.94598388671875)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlDash', INT(0)])
    CallFunction("chr_face", [INT(106), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(106), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5258), INT(0), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(61015), INT(0), 'EV_01_07_00_BTL_1'])
    Command("Cmd_system_03", [INT(61016), INT(0), 'EV_01_07_00_BTL_2'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(61017), INT(0), 'EV_01_07_00_BTL_3'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_turn_to", [INT(61015), FLOAT(112.47598266601562), multiply(FLOAT(170.0), FLOAT(1.1999998092651367)), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_stop_se", [INT(41268), INT(4)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-253.844970703125), FLOAT(1.4839997291564941), FLOAT(-70.70797729492188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.71099853515625), FLOAT(-78.11898803710938), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.104999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-253.38494873046875), FLOAT(1.0339999198913574), FLOAT(-71.33297729492188), FLOAT(1.299999713897705), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.390998840332031), FLOAT(-80.55899047851562), FLOAT(5.0), FLOAT(1.299999713897705), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.147998809814453), FLOAT(1.299999713897705), INT(2), INT(-1)])
    CallFunction("chr_turn_to", [INT(61016), FLOAT(109.54498291015625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61019), FLOAT(132.74200439453125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61021), FLOAT(158.3289794921875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61017), FLOAT(108.78997802734375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61018), FLOAT(123.75799560546875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61020), FLOAT(109.3280029296875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61022), FLOAT(96.427001953125), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_system_03", [INT(3), INT(0), 'EV_01_07_00_AARON_ATK'])
    JumpWhenFalse("Loc_190", equal(LoadVar("VAR_0"), INT(5)))
    Command("Cmd_system_03", [INT(5), INT(0), 'EV_01_07_00_BERGARD_ATK'])

    Label("Loc_190")

    JumpWhenFalse("Loc_191", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_system_03", [INT(6), INT(0), 'EV_01_07_00_RISETTE_ATK'])

    Label("Loc_191")

    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_system_03", [INT(0), INT(0), 'EV_01_07_00_VAN_ATK'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_stop_se", [INT(12104), INT(1)])
    CallFunction("camera_lookat", [FLOAT(-259.825927734375), FLOAT(0.3049999475479126), FLOAT(-65.49099731445312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.309999942779541), FLOAT(95.94998168945312), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.508998870849609), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.681999206542969), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(61016), FLOAT(1.114999771118164), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("camera_lookat", [FLOAT(-263.5169677734375), FLOAT(0.3559999465942383), FLOAT(-65.72897338867188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8899998664855957), FLOAT(-109.64999389648438), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8519997596740723), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(61015), FLOAT(-255.4639892578125), FLOAT(-0.8289999961853027), FLOAT(-70.364990234375), FLOAT(112.47598266601562)])
    CallFunction("chr_look_chr", [INT(5258), INT(3), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5258), '<#E_E#M_2#B_0>', INT(11), INT(30954), 'É a Soluções Arkride!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(61016), INT(2), 'AniEvBtlKnockDownEnd'])
    Command("Cmd_text_06", [INT(106), '<#E_E#M_2#B_0>', INT(11), INT(30955), 'O-O que vocês estão fazendo aqui?!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_MOVE_TURN_DASH", [INT(0), FLOAT(-262.0869140625), FLOAT(-1.126999855041504), FLOAT(-64.46600341796875), FLOAT(129.4549560546875), FLOAT(170.0), multiply(FLOAT(4.0), FLOAT(1.5))])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-252.09295654296875), FLOAT(-0.10400000214576721), FLOAT(-67.74398803710938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.479999542236328), FLOAT(-79.50900268554688), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(10.0)])
    CallFunction("chr_turn_to", [INT(61019), FLOAT(227.197998046875), multiply(FLOAT(170.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(61021), FLOAT(236.55096435546875), multiply(FLOAT(170.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-257.06201171875), FLOAT(-0.8909997940063477), FLOAT(-78.3280029296875), FLOAT(21.37999725341797)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-258.6099853515625), FLOAT(-0.7760000228881836), FLOAT(-78.64999389648438), FLOAT(330.9349365234375)])
    CallFunction("chr_look_chr", [INT(0), INT(61015), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(106), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', INT(11), INT(30956), 'O Hazel pediu pra gente vir ver como você está. Podemos', INT(10), 'assumir daqui!'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(61016), FLOAT(282.3779296875), multiply(FLOAT(170.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(106), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(1), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-261.242919921875), FLOAT(0.1369999647140503), FLOAT(-73.14498901367188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.229999542236328), FLOAT(160.3499755859375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.81399917602539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-263.1439208984375), FLOAT(-1.066999912261963), FLOAT(-65.39700317382812), FLOAT(117.22000122070312)])
    CallFunction("chr_look_chr", [INT(4), INT(5258), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(330.9349365234375), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_6#B_0>', INT(11), INT(30957), 'Vá para a retaguarda e deixe o resto com a gente!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(106), INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5258), INT(4), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(106), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-263.8369140625), FLOAT(0.4309999942779541), FLOAT(-66.06900024414062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-264.595947265625), FLOAT(0.4249999523162842), FLOAT(-67.59698486328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5258), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(30958), 'C-Certo! Mas ainda vou dar cobertura de', INT(10), 'lá!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(106), INT(5258), FLOAT(0.5)])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEv30020r', FLOAT(0.3999999761581421)])
    CallFunction("chr_move_to", [INT(5258), FLOAT(-258.8509521484375), FLOAT(-0.560999870300293), FLOAT(-79.0419921875), FLOAT(4.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("camera_lookat", [FLOAT(-262.9049072265625), FLOAT(0.27799999713897705), FLOAT(-65.49798583984375), INT(2), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(11008), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.34999990463256836)])
    CallFunction("sound_play_se", [INT(11009), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-262.5999755859375), FLOAT(0.3309999704360962), FLOAT(-64.95599365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.857999801635742), FLOAT(-112.8809814453125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.685999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8229999542236328), INT(15), INT(2), INT(-1)])
    CallFunction("chr_stop_move", [INT(5258), INT(0)])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEv30020', INT(0)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-260.27099609375), FLOAT(-0.7999999523162842), FLOAT(-78.91799926757812), FLOAT(329.6749267578125)])
    CallFunction("chr_look_chr", [INT(106), INT(61015), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(106), '<#E[#70s32[autoE2]]#M_2#B_0>', INT(11), INT(30959), 'Não acredito que vou dizer isso, mas agradeço o', INT(10), 'reforço! Mas não baixem a guarda—tem algo', INT(10), 'estranho com esse monstro!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', INT(11), INT(30960), 'Valeu pelo aviso. Bom finalmente lutar', INT(10), 'lado a lado pra variar. Vamos lá, Alvis!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-257.1409912109375), FLOAT(0.3049999475479126), FLOAT(-78.32699584960938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.217998504638672), FLOAT(-140.720947265625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0260000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1539998054504395), INT(6), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0>', INT(11), INT(30961), 'Um alvo grande e sete médios. Pronta', INT(10), 'para engajar!'])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-253.26495361328125), FLOAT(1.1489996910095215), FLOAT(-70.9229736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.621997833251953), FLOAT(-79.760986328125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.114999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(26.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-253.30096435546875), FLOAT(1.0439996719360352), FLOAT(-70.91299438476562), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.621997833251953), FLOAT(-79.760986328125), FLOAT(5.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.4720001220703125), INT(3), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(3), INT(2), INT(-1)])
    Command("SetAnimation", [INT(61015), INT(2), 'AniEvAttack4'])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvMonApl01'])
    CallFunction("sound_play_se", [INT(41110), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2badb
    set_current_function("EV_01_07_00_END")
    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_01_01_SetGuest_ALVIS', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_01_01_SetExtra_REGINA', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_EV_01_07_00', UNDEF(0x0), 'btl_EV_01_07_00', UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

#Instructions EV_01_07_00_END

    CallFunction("party_copy", [INT(3), INT(0)])
    CallFunction("party_join", [INT(106), INT(3), INT(1)])
    CallFunction("party_join", [INT(5258), INT(3), or1(INT(1), INT(256))])
    CallFunction("party_change", [INT(3)])
    CallFunctionFromAnotherScript("system2", "ED9_3_01_01_SetGuest_ALVIS", [])
    CallFunctionFromAnotherScript("system2", "ED9_3_01_01_SetExtra_REGINA", [])
    CallFunction("EVENT_END_BTL", ['BT_AREA_EV_01_07_00', 'btl_EV_01_07_00', INT(128), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2bba2
    set_current_function("EV_01_07_01")
    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(213), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-239.74896240234375), UNDEF(0x0), FLOAT(-0.623999834060669), UNDEF(0x0), FLOAT(-79.62997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.75299835205078), UNDEF(0x0), FLOAT(124.49398803710938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.906997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(11091), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0), 'mon3012', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(11091), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(11091), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[7]#G[4]#M[2]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L[7]#G[3]#M[2]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-247.740966796875), UNDEF(0x0), FLOAT(-1.0489997863769531), UNDEF(0x0), FLOAT(-72.53900146484375), UNDEF(0x0), FLOAT(129.4549560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-246.66998291015625), UNDEF(0x0), FLOAT(-1.114999771118164), UNDEF(0x0), FLOAT(-71.28997802734375), UNDEF(0x0), FLOAT(135.302978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-247.9029541015625), UNDEF(0x0), FLOAT(-1.0409998893737793), UNDEF(0x0), FLOAT(-74.135986328125), UNDEF(0x0), FLOAT(118.62997436523438), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-247.93096923828125), UNDEF(0x0), FLOAT(-1.0729999542236328), UNDEF(0x0), FLOAT(-71.33697509765625), UNDEF(0x0), FLOAT(139.4649658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-249.13995361328125), UNDEF(0x0), FLOAT(-1.065000057220459), UNDEF(0x0), FLOAT(-73.81997680664062), UNDEF(0x0), FLOAT(121.8079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-248.739990234375), UNDEF(0x0), FLOAT(-1.0739998817443848), UNDEF(0x0), FLOAT(-72.87100219726562), UNDEF(0x0), FLOAT(123.38699340820312), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), FLOAT(-249.68798828125), UNDEF(0x0), FLOAT(-1.0479998588562012), UNDEF(0x0), FLOAT(-75.19998168945312), UNDEF(0x0), FLOAT(93.18499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-253.6009521484375), UNDEF(0x0), FLOAT(-0.9129998683929443), UNDEF(0x0), FLOAT(-74.98199462890625), UNDEF(0x0), FLOAT(93.18399047851562), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0060', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30000', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-241.11798095703125), UNDEF(0x0), FLOAT(-0.9709999561309814), UNDEF(0x0), FLOAT(-78.43798828125), UNDEF(0x0), FLOAT(291.5859375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41110), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-241.09698486328125), UNDEF(0x0), FLOAT(0.3179999589920044), UNDEF(0x0), FLOAT(-79.61099243164062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.33599853515625), UNDEF(0x0), FLOAT(137.96795654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.696998596191406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.782997131347656), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41550), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(400.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-243.03497314453125), UNDEF(0x0), FLOAT(0.2149999737739563), UNDEF(0x0), FLOAT(-79.1519775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(54.373992919921875), UNDEF(0x0), FLOAT(-139.16094970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.058998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.458999633789062), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.50299072265625), UNDEF(0x0), FLOAT(0.6380000114440918), UNDEF(0x0), FLOAT(-72.125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.393999099731445), UNDEF(0x0), FLOAT(127.197998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.303999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.19999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.979999542236328), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(41550), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.00299072265625), UNDEF(0x0), FLOAT(0.42100000381469727), UNDEF(0x0), FLOAT(-72.7449951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.913997650146484), UNDEF(0x0), FLOAT(-81.80398559570312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2939996719360352), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L[7]#G[3]#M[2]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30962), UNDEF(0x0), '(...?!)', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_8#M[2]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30963), UNDEF(0x0), '(Th-That...)', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_6#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30964), UNDEF(0x0), '(What was that...?)', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-249.56396484375), UNDEF(0x0), FLOAT(0.340999960899353), UNDEF(0x0), FLOAT(-75.12899780273438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.52197265625), UNDEF(0x0), FLOAT(0.34499990940093994), UNDEF(0x0), FLOAT(-76.34597778320312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30001', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30965), UNDEF(0x0), 'Th-That thing sure gave us a run for our mira.', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41127), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), 'Regina', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30966), UNDEF(0x0), '<S5>Alvis!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-249.82696533203125), UNDEF(0x0), FLOAT(0.35099995136260986), UNDEF(0x0), FLOAT(-75.41098022460938), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-250.18695068359375), UNDEF(0x0), FLOAT(-1.0479998588562012), UNDEF(0x0), FLOAT(-75.1719970703125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-249.7469482421875), UNDEF(0x0), FLOAT(0.38099992275238037), UNDEF(0x0), FLOAT(-75.17398071289062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.46697998046875), UNDEF(0x0), FLOAT(-0.02499999850988388), UNDEF(0x0), FLOAT(-74.60598754882812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.30596923828125), UNDEF(0x0), FLOAT(-0.07699999213218689), UNDEF(0x0), FLOAT(-74.53399658203125), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_E#M[H]#B[6]', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E[H]#M_6#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv74135', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv74135', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41024), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_E#M_6#B[6]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30967), UNDEF(0x0), 'Whoa! Regina?!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-249.78497314453125), UNDEF(0x0), FLOAT(0.41100001335144043), UNDEF(0x0), FLOAT(-75.10098266601562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.667999267578125), UNDEF(0x0), FLOAT(-133.4749755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.000999927520752), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.252998352050781), UNDEF(0x0), FLOAT(-126.74697875976562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-247.469970703125), UNDEF(0x0), FLOAT(-1.0409998893737793), UNDEF(0x0), FLOAT(-73.18597412109375), UNDEF(0x0), FLOAT(227.45196533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-248.02398681640625), UNDEF(0x0), FLOAT(-1.054999828338623), UNDEF(0x0), FLOAT(-72.447998046875), UNDEF(0x0), FLOAT(215.24896240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-247.4169921875), UNDEF(0x0), FLOAT(-1.0219998359680176), UNDEF(0x0), FLOAT(-74.20700073242188), UNDEF(0x0), FLOAT(250.14996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-248.8609619140625), UNDEF(0x0), FLOAT(-1.0799999237060547), UNDEF(0x0), FLOAT(-72.20797729492188), UNDEF(0x0), FLOAT(201.57196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-250.5570068359375), UNDEF(0x0), FLOAT(-1.109999656677246), UNDEF(0x0), FLOAT(-73.06198120117188), UNDEF(0x0), FLOAT(171.8189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-249.74200439453125), UNDEF(0x0), FLOAT(-1.0939998626708984), UNDEF(0x0), FLOAT(-72.60897827148438), UNDEF(0x0), FLOAT(175.490966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_4#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_A#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30968), UNDEF(0x0), 'What were you even thinking? I never asked you to', UNDEF(0x0), INT(10), UNDEF(0x0), 'sacrifice yourself for me!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E[H]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30969), UNDEF(0x0), "You are just so...infuriating! That's it. I'm gonna get", UNDEF(0x0), INT(10), UNDEF(0x0), "that B-rank promotion, and then you'll never be able", UNDEF(0x0), INT(10), UNDEF(0x0), 'to try anything like that again!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_8#M_0#B[6]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30970), UNDEF(0x0), 'Regina...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.4949951171875), UNDEF(0x0), FLOAT(0.13599997758865356), UNDEF(0x0), FLOAT(-73.71298217773438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.007999420166016), UNDEF(0x0), FLOAT(42.2969970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2599992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_A#M_0#B_0>', UNDEF(0x0), "Yooo, we've got a lovers' quarrel on our hands. Quick,", UNDEF(0x0), INT(10), UNDEF(0x0), 'someone grab the popcorn!', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "Aww. They're acting all lovey-dovey. This is so cute!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), "<K>Ah! Th-This isn't what it looks—hey! Stop staring at", UNDEF(0x0), INT(10), UNDEF(0x0), 'us like that!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "Carry on, my man. Just pretend like we're not", UNDEF(0x0), INT(10), UNDEF(0x0), 'even here.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "Ahaha... Well, we're glad to see you're all right.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_0#B[7]>', UNDEF(0x0), '<KR>I have to wonder why a monster that strong would be', UNDEF(0x0), INT(10), UNDEF(0x0), 'roaming around so close to the capital.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40200), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-249.51898193359375), UNDEF(0x0), FLOAT(0.4309999942779541), UNDEF(0x0), FLOAT(-75.39398193359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.713996887207031), UNDEF(0x0), FLOAT(-50.70500183105469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2839999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1369996070861816), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), FLOAT(-250.198974609375), UNDEF(0x0), FLOAT(-1.0479998588562012), UNDEF(0x0), FLOAT(-75.37698364257812), UNDEF(0x0), FLOAT(82.58297729492188), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5258), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'A call from Hazel?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "B-But we couldn't get through to him at all just a", UNDEF(0x0), INT(10), UNDEF(0x0), 'minute ago.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(40200), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(10503), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11091), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40222), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(11091), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-248.81298828125), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-74.54898071289062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.24899673461914), UNDEF(0x0), FLOAT(-32.63999938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.615999221801758), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11091), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<C1>Ah! It finally went through! I'm relieved to see you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'unharmed.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11091), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<C1>I assume Arkride is in part to thank for that.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<KR>That's right. Sorry to have worried you like that,", UNDEF(0x0), INT(10), UNDEF(0x0), 'Hazel.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<K>We didn't do that much, honestly. That bein' said, we", UNDEF(0x0), INT(10), UNDEF(0x0), "should probably talk about this in a li'l more depth,", UNDEF(0x0), INT(10), UNDEF(0x0), 'considering what happened.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<K>Definitely. There was something strange about that', UNDEF(0x0), INT(10), UNDEF(0x0), 'monster—and the same can be said of those unstable', UNDEF(0x0), INT(10), UNDEF(0x0), 'orbal waves.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5258), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5258), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<KR>So you guys noticed that, too, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(106), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>We were trying to get to the bottom of those network', UNDEF(0x0), INT(10), UNDEF(0x0), "disturbances, which led us out here. And that's when", UNDEF(0x0), INT(10), UNDEF(0x0), 'we were ambushed.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11091), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<C1>Understood. In any event, Zin and Fie should be', UNDEF(0x0), INT(10), UNDEF(0x0), 'returning shortly.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11091), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<C1>If it wouldn't be too much trouble, could you come by", UNDEF(0x0), INT(10), UNDEF(0x0), 'the guild soon?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40223), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 189,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After driving back to Edith with the two bracers in', UNDEF(0x0), INT(10), UNDEF(0x0), "tow, Van's group stopped briefly by the office to drop", UNDEF(0x0), INT(10), UNDEF(0x0), "off Van's pickup truck.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>They then hopped into another vehicle the guild sent', UNDEF(0x0), INT(10), UNDEF(0x0), 'to pick them up and together made their way to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Edith guild branch.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_07_01

    CallFunction("party_change", [INT(0)])
    CallFunction("EVENT_BEGIN", [INT(213)])
    CallFunction("camera_lookat", [FLOAT(-239.74896240234375), FLOAT(-0.623999834060669), FLOAT(-79.62997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(31.75299835205078), FLOAT(124.49398803710938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.906997680664062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_192", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_192")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_193", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_193")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(106), '', '', INT(0)])
    CallFunction("chr_create", [INT(11091), '', '', INT(0)])
    CallFunction("chr_create", [INT(5258), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), '', 'mon3012', INT(0)])
    JumpWhenFalse("Loc_194", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_create", [INT(6), '', '', INT(0)])

    Label("Loc_194")

    JumpWhenFalse("Loc_195", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_195")

    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(106), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11091), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5258), INT(0), INT(0)])
    JumpWhenFalse("Loc_196", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])

    Label("Loc_196")

    JumpWhenFalse("Loc_197", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_197")

    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(11091), INT(2)])
    Command("SetAnimation", [INT(40301), INT(3), 'AniEFactor', INT(-1), INT(1), INT(1)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    JumpWhenFalse("Loc_198", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_face", [LoadVar("VAR_0"), '#L[7]#G[4]#M[2]#B_0#S_1'])
    JUMP('Loc_199')

    Label("Loc_198")

    CallFunction("chr_face", [LoadVar("VAR_0"), '#L[7]#G[3]#M[2]#B_0#S_1'])

    Label("Loc_199")

    CallFunction("chr_face", [INT(106), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_8#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-247.740966796875), FLOAT(-1.0489997863769531), FLOAT(-72.53900146484375), FLOAT(129.4549560546875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-246.66998291015625), FLOAT(-1.114999771118164), FLOAT(-71.28997802734375), FLOAT(135.302978515625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-247.9029541015625), FLOAT(-1.0409998893737793), FLOAT(-74.135986328125), FLOAT(118.62997436523438)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-247.93096923828125), FLOAT(-1.0729999542236328), FLOAT(-71.33697509765625), FLOAT(139.4649658203125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-249.13995361328125), FLOAT(-1.065000057220459), FLOAT(-73.81997680664062), FLOAT(121.8079833984375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-248.739990234375), FLOAT(-1.0739998817443848), FLOAT(-72.87100219726562), FLOAT(123.38699340820312)])
    CallFunction("PARTY_SETARM", [INT(0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(106), FLOAT(-249.68798828125), FLOAT(-1.0479998588562012), FLOAT(-75.19998168945312), FLOAT(93.18499755859375)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-253.6009521484375), FLOAT(-0.9129998683929443), FLOAT(-74.98199462890625), FLOAT(93.18399047851562)])
    Command("SetAnimation", [INT(106), INT(3), 'AniAttachEqu0060'])
    Command("SetAnimation", [INT(106), INT(2), 'AniEv30000', INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-241.11798095703125), FLOAT(-0.9709999561309814), FLOAT(-78.43798828125), FLOAT(291.5859375)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniWait'])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("sound_play_se", [INT(41110), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-241.09698486328125), FLOAT(0.3179999589920044), FLOAT(-79.61099243164062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(33.33599853515625), FLOAT(137.96795654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.696998596191406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.782997131347656), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvBtlDead'])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(41550), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEFactor'])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(400.0), FLOAT(1.0), FLOAT(0.09999999403953552), INT(0), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-243.03497314453125), FLOAT(0.2149999737739563), FLOAT(-79.1519775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(54.373992919921875), FLOAT(-139.16094970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.058998107910156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.458999633789062), INT(2), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("set_game_speed", [FLOAT(0.09999999403953552), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("set_game_speed", [INT(1), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("screen_blur_end", [FLOAT(0.5), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-248.50299072265625), FLOAT(0.6380000114440918), FLOAT(-72.125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.393999099731445), FLOAT(127.197998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.303999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.19999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.979999542236328), FLOAT(1.3999996185302734), INT(3), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40301), FLOAT(0.0), FLOAT(0.25), INT(3)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(-4.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(41550), FLOAT(0.19999998807907104)])
    CallFunction("sound_stop_se", [INT(41560), FLOAT(0.19999998807907104)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("camera_lookat", [FLOAT(-248.00299072265625), FLOAT(0.42100000381469727), FLOAT(-72.7449951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.913997650146484), FLOAT(-81.80398559570312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2939996719360352), FLOAT(1.5), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#L[7]#G[3]#M[2]#B_0#S_1>', INT(11), INT(30962), '(...?!)'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_200", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(6), '<#E_8#M[2]#B_0#S_1>', INT(11), INT(30963), '(I-Isso...)'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_201')

    Label("Loc_200")

    Command("Cmd_text_06", [INT(5), '<#E_6#M[2]#B_0>', INT(11), INT(30964), '(O que foi aquilo...?)'])
    CallFunction("wait_prompt", [])

    Label("Loc_201")

    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-249.56396484375), FLOAT(0.340999960899353), FLOAT(-75.12899780273438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-248.52197265625), FLOAT(0.34499990940093994), FLOAT(-76.34597778320312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.699996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(106), INT(2), 'AniEv30001', INT(0)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(106), '<#E[9]#M_2#B_0>', INT(11), INT(30965), 'A-Aquela coisa deu um trabalhão pra gente.'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41127), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.019999995827674866), FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_display_name", [INT(5258), 'Regina'])
    Command("Cmd_text_06", [INT(5258), '<#E_8#M_6#B_0>', INT(11), INT(30966), '<S5>Alvis!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(5258), ''])
    CallFunction("camera_lookat", [FLOAT(-249.82696533203125), FLOAT(0.35099995136260986), FLOAT(-75.41098022460938), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(106), '#E_E#M_2#B_0'])
    CallFunction("chr_move_to", [INT(5258), FLOAT(-250.18695068359375), FLOAT(-1.0479998588562012), FLOAT(-75.1719970703125), FLOAT(2.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-249.7469482421875), FLOAT(0.38099992275238037), FLOAT(-75.17398071289062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-248.46697998046875), FLOAT(-0.02499999850988388), FLOAT(-74.60598754882812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-248.30596923828125), FLOAT(-0.07699999213218689), FLOAT(-74.53399658203125), INT(2), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(5258), INT(0)])
    CallFunction("chr_face", [INT(106), '#E_E#M[H]#B[6]'])
    CallFunction("chr_face", [INT(5258), '#E[H]#M_6#B_0'])
    Command("SetAnimation", [INT(106), INT(2), 'AniEv74135', INT(-1)])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEv74135', INT(-1)])
    CallFunction("CHR_SET_POS_REL", [INT(5258), INT(106), INT(0), FLOAT(0.0), FLOAT(-0.5), INT(0)])
    CallFunction("sound_play_se", [INT(41024), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("CHR_LOOK_RIGHT", [INT(106), INT(30), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(106), '<#E_E#M_6#B[6]>', INT(11), INT(30967), 'Uou! Regina?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-249.78497314453125), FLOAT(0.41100001335144043), FLOAT(-75.10098266601562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-20.667999267578125), FLOAT(-133.4749755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.000999927520752), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.252998352050781), FLOAT(-126.74697875976562), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-247.469970703125), FLOAT(-1.0409998893737793), FLOAT(-73.18597412109375), FLOAT(227.45196533203125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-248.02398681640625), FLOAT(-1.054999828338623), FLOAT(-72.447998046875), FLOAT(215.24896240234375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-247.4169921875), FLOAT(-1.0219998359680176), FLOAT(-74.20700073242188), FLOAT(250.14996337890625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-248.8609619140625), FLOAT(-1.0799999237060547), FLOAT(-72.20797729492188), FLOAT(201.57196044921875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-250.5570068359375), FLOAT(-1.109999656677246), FLOAT(-73.06198120117188), FLOAT(171.8189697265625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-249.74200439453125), FLOAT(-1.0939998626708984), FLOAT(-72.60897827148438), FLOAT(175.490966796875)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_4#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_A#M_0#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("CHR_HEAD_NO", [INT(5258), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(5258), '<#E[9]#M_2#B_0>', INT(11), INT(30968), 'O que você tinha na cabeça? Eu nunca pedi pra você', INT(10), 'se sacrificar por mim!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_DOWN", [INT(5258), INT(10), INT(1)])
    Command("Cmd_text_06", [INT(5258), '<#E[H]#M_6#B_0>', INT(11), INT(30969), 'Você é tão... irritante! É isso. Eu vou conseguir', INT(10), 'aquela promoção pro rank B, e aí você nunca mais vai', INT(10), 'poder tentar algo assim de novo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(106), '<#E_8#M_0#B[6]>', INT(11), INT(30970), 'Regina...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-248.4949951171875), FLOAT(0.13599997758865356), FLOAT(-73.71298217773438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.007999420166016), FLOAT(42.2969970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2599992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("PARTY_ANI_DISARM", [FLOAT(0.04999999701976776)])
    CallFunction("PARTY_LOOK_CHR", [INT(106), FLOAT(0.2999999523162842), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(3), '<#E_A#M_0#B_0>', 'Eita, temos uma briga de casal rolando. Rápido,', INT(10), 'alguém pega a pipoca!'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(2), INT(3), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(2), '<#E[5]#M_0#B_0>', 'Aww. Eles estão todos apaixonadinhos. Que fofo!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RIGHT", [INT(106), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(106), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(106), '<#E_8#M_6#B_0>', '<K>Ah! N-Não é o que parece—ei! Parem de olhar pra', INT(10), 'gente desse jeito!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', 'Prossiga, meu chapa. Finja que a gente nem', INT(10), 'tá aqui.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(3), 'AniEvWait2'])
    Command("Cmd_text_06", [INT(1), '<#E[5]#M_0#B_0>', 'Ahaha... Bom, ficamos felizes em ver que vocês estão bem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_0#B[7]>', '<KR>Eu me pergunto por que um monstro tão forte estaria', INT(10), 'vagando tão perto da capital.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(40200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(106), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5258), '#E_E#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-249.51898193359375), FLOAT(0.4309999942779541), FLOAT(-75.39398193359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.713996887207031), FLOAT(-50.70500183105469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2839999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1369996070861816), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(5258), FLOAT(-250.198974609375), FLOAT(-1.0479998588562012), FLOAT(-75.37698364257812), FLOAT(82.58297729492188)])
    Command("SetAnimation", [INT(106), INT(2), 'AniEvPhoneLook', INT(-1)])
    Command("SetAnimation", [INT(5258), INT(2), 'AniEvWait', INT(1)])
    CallFunction("chr_look_chr", [INT(106), INT(65535), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(5258), INT(0)])
    Command("Cmd_text_06", [INT(106), '<#E_2#M_2#B_0>', 'Uma chamada do Hazel?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5258), '<#E_8#M_2#B_0>', 'M-Mas não conseguíamos falar com ele de jeito nenhum', INT(10), 'um minuto atrás.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(40200), FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(10503), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(11091), '#E_2#M_2#B_0'])
    CallFunction("sound_play_se", [INT(40222), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_open_phone_cutin", [INT(1), INT(1), INT(11091), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_lookat", [FLOAT(-248.81298828125), FLOAT(0.04999999701976776), FLOAT(-74.54898071289062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.24899673461914), FLOAT(-32.63999938964844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.615999221801758), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(11091), '<#E_2#M_0#B_0>', '<C1>Ah! Finalmente completou! Estou aliviado em ver que você', INT(10), 'está ileso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11091), '<#E_8#M_0#B_0>', '<C1>Imagino que o Arkride seja em parte responsável por isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(106), '<#E_8#M_0#B_0>', '<KR>É isso mesmo. Desculpe ter preocupado você desse jeito,', INT(10), 'Hazel.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Não fizemos muita coisa, na real. Dito isso, a gente', INT(10), 'devia conversar sobre isso com um pouco mais de', INT(10), 'detalhes, considerando o que rolou.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_0#B_0>', '<K>Com certeza. Tinha algo estranho com aquele', INT(10), 'monstro—e o mesmo vale praquelas ondas', INT(10), 'orbais instáveis.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5258), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(106), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5258), '<#E_8#M_2#B_0>', '<KR>Então vocês notaram isso também, hein?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(106), '<#E_2#M_2#B_0>', '<KR>Estávamos tentando entender aquelas perturbações na', INT(10), 'rede, o que nos trouxe aqui. E foi aí que', INT(10), 'fomos emboscados.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11091), '<#E[1]#M_2#B_0>', '<C1>Entendido. De qualquer forma, Zin e Fie devem', INT(10), 'retornar em breve.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11091), '<#E_0#M_0#B_0>', '<C1>Se não for muito incômodo, vocês poderiam passar na', INT(10), 'guilda logo?'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(40223), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Após voltar para Edith com os dois bracers a', INT(10), 'reboque, o grupo de Van parou brevemente no escritório para', INT(10), 'deixar a caminhonete do Van.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Eles então entraram em outro veículo que a guilda enviou', INT(10), 'para buscá-los e foram juntos para a', INT(10), 'filial da guilda em Edith.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2df83
    set_current_function("EV_01_07_01_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_07_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2dfa7
    set_current_function("QSM004_00_00")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(7730), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-237.5570068359375), UNDEF(0x0), FLOAT(0.5269999504089355), UNDEF(0x0), FLOAT(-84.48300170898438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8249998092651367), UNDEF(0x0), FLOAT(-80.92999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-230.90496826171875), UNDEF(0x0), FLOAT(-0.9249999523162842), UNDEF(0x0), FLOAT(-85.13198852539062), UNDEF(0x0), FLOAT(254.91998291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A fearsome foe is prowling around.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM004_00_00

    CallFunction("EVENT_BEGIN", [INT(7730)])
    CallFunction("camera_lookat", [FLOAT(-237.5570068359375), FLOAT(0.5269999504089355), FLOAT(-84.48300170898438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8249998092651367), FLOAT(-80.92999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-230.90496826171875), FLOAT(-0.9249999523162842), FLOAT(-85.13198852539062), FLOAT(254.91998291015625)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("CHR_SETARM", [INT(0), INT(0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Um inimigo temível está rondando.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSM004_00_00_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e27a
    set_current_function("QSM004_00_00_END")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(54), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSM004_00_00', UNDEF(0x0), 'btl_QSM004_00_00', UNDEF(0x0), INT(128), UNDEF(0x0), INT(7731), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(34860), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-206.39300537109375), UNDEF(0x0), FLOAT(-0.9249999523162842), UNDEF(0x0), FLOAT(-87.15298461914062), UNDEF(0x0), FLOAT(271.7049560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-88.29498291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM004_00_00_END

    CallFunction("QSM004_00_00_SELECT_00", [])
    CallFunction("QuestBattleFind", [INT(54)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_202", equal(LoadResult(0), INT(0)))
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSM004_00_00', 'btl_QSM004_00_00', INT(128), INT(7731)])
    JUMP('Loc_203')

    Label("Loc_202")

    CallFunction("reset_flag", [INT(34860)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-206.39300537109375), FLOAT(-0.9249999523162842), FLOAT(-87.15298461914062), FLOAT(271.7049560546875)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-88.29498291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])

    Label("Loc_203")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e37a
    set_current_function("QSM004_00_00_SELECT_00")
    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions QSM004_00_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_204", equal(LoadResult(0), INT(-1)))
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
    JumpWhenFalse("Loc_205", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_206')

    Label("Loc_205")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_206")

    POP(4)

    Label("Loc_204")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e4cc
    set_current_function("QSM004_00_01")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(7731), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM004_00_01

    CallFunction("EVENT_BEGIN", [INT(7731)])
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
#original file addr: 0x2e583
    set_current_function("QSM004_00_01_END")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(54), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(54), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-205.948974609375), UNDEF(0x0), FLOAT(-0.9289999008178711), UNDEF(0x0), FLOAT(-84.06097412109375), UNDEF(0x0), FLOAT(264.0609130859375), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-95.93899536132812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM004_00_01_END

    CallFunction("QuestBattleResult", [INT(54)])
    CallFunction("QuestEnd", [INT(54)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-205.948974609375), FLOAT(-0.9289999008178711), FLOAT(-84.06097412109375), FLOAT(264.0609130859375)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-95.93899536132812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e625
    set_current_function("CN_07_01_00")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(3123), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.14099884033203), UNDEF(0x0), FLOAT(-5.322999954223633), UNDEF(0x0), FLOAT(88.67498779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8029999732971191), UNDEF(0x0), FLOAT(164.49298095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7739996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'veh5004', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e48isu00', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e48isu00', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'e48evt00', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-21.91399383544922), UNDEF(0x0), FLOAT(-5.941999435424805), UNDEF(0x0), FLOAT(87.4229736328125), UNDEF(0x0), FLOAT(321.4869384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-26.243995666503906), UNDEF(0x0), FLOAT(-5.951000213623047), UNDEF(0x0), FLOAT(87.79998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-20.27599334716797), UNDEF(0x0), FLOAT(-6.056999206542969), UNDEF(0x0), FLOAT(84.583984375), UNDEF(0x0), FLOAT(247.010986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-23.822998046875), UNDEF(0x0), FLOAT(-5.944999694824219), UNDEF(0x0), FLOAT(87.54998779296875), UNDEF(0x0), FLOAT(44.60099792480469), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-21.889999389648438), UNDEF(0x0), FLOAT(-5.941999435424805), UNDEF(0x0), FLOAT(87.41400146484375), UNDEF(0x0), FLOAT(321.5830078125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-23.82799530029297), UNDEF(0x0), FLOAT(-5.940999984741211), UNDEF(0x0), FLOAT(87.573974609375), UNDEF(0x0), FLOAT(54.2449951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-22.88299560546875), UNDEF(0x0), FLOAT(-5.951999664306641), UNDEF(0x0), FLOAT(88.10699462890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Van explained the situation to Agnès and they parted', UNDEF(0x0), INT(10), UNDEF(0x0), 'ways for the time being.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>He then met up with Bergard, and they took his bike', UNDEF(0x0), INT(10), UNDEF(0x0), 'to the western suburbs of the city.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41644), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41644), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Gah... This ain't easy.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>Heh. There's a trick to those metal matches.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>You have to do it like...this. Here, give it another try.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>Like...this, huh...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41644), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41644), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41373), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41645), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(41373), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.912994384765625), UNDEF(0x0), FLOAT(-5.522998809814453), UNDEF(0x0), FLOAT(88.25497436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.29399108886719), UNDEF(0x0), FLOAT(163.56500244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.871999979019165), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.061999797821045), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40161), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(40161), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.875), UNDEF(0x0), FLOAT(-5.48499870300293), UNDEF(0x0), FLOAT(87.69000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.1199951171875), UNDEF(0x0), FLOAT(-5.302000045776367), UNDEF(0x0), FLOAT(90.05999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.91699981689453), UNDEF(0x0), FLOAT(-5.131999969482422), UNDEF(0x0), FLOAT(87.68597412109375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Haaah, I feel like I could look into the fire forever.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "Maybe it's because it was so much trouble to get", UNDEF(0x0), INT(10), UNDEF(0x0), 'it going...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(40161), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.25), UNDEF(0x0), FLOAT(-4.767000198364258), UNDEF(0x0), FLOAT(87.58999633789062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3629999160766602), UNDEF(0x0), FLOAT(-101.14498901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2579998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'One of the best parts of camping is enjoying the', UNDEF(0x0), INT(10), UNDEF(0x0), 'effort that goes into making things work.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'In this age of convenience, one could call struggle a', UNDEF(0x0), INT(10), UNDEF(0x0), 'luxury of sorts.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Gotta say, relaxing like this is different from when I', UNDEF(0x0), INT(10), UNDEF(0x0), 'had to camp out for 4SPGs.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>I'm starting to get why you're so bent on traveling", UNDEF(0x0), INT(10), UNDEF(0x0), 'around by bike.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "I'm just glad I won't have to worry about my kindling", UNDEF(0x0), INT(10), UNDEF(0x0), 'getting wet anymore.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40803), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Why don't I boil water and make us some coffee?", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.597999572753906), UNDEF(0x0), FLOAT(-4.68699836730957), UNDEF(0x0), FLOAT(87.5479736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.010000228881836), UNDEF(0x0), FLOAT(-107.59698486328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7589998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_A#M_0#B_0>', UNDEF(0x0), 'By the way, Van... Have you ever put roasted', UNDEF(0x0), INT(10), UNDEF(0x0), 'marshmallows in your coffee before?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.214996337890625), UNDEF(0x0), FLOAT(-4.706998825073242), UNDEF(0x0), FLOAT(87.49600219726562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.327999114990234), UNDEF(0x0), FLOAT(123.21298217773438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9010000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8009998798370361), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), 'Have I WHAT?! That sounds awesome!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_07_01_00

    CallFunction("EVENT_BEGIN", [INT(3123)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-23.14099884033203), FLOAT(-5.322999954223633), FLOAT(88.67498779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8029999732971191), FLOAT(164.49298095703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7739996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'veh5004', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e48isu00', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'e48isu00', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'e48evt00', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-21.91399383544922), FLOAT(-5.941999435424805), FLOAT(87.4229736328125), FLOAT(321.4869384765625)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(-26.243995666503906), FLOAT(-5.951000213623047), FLOAT(87.79998779296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-20.27599334716797), FLOAT(-6.056999206542969), FLOAT(84.583984375), FLOAT(247.010986328125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-23.822998046875), FLOAT(-5.944999694824219), FLOAT(87.54998779296875), FLOAT(44.60099792480469)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-21.889999389648438), FLOAT(-5.941999435424805), FLOAT(87.41400146484375), FLOAT(321.5830078125)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-23.82799530029297), FLOAT(-5.940999984741211), FLOAT(87.573974609375), FLOAT(54.2449951171875)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-22.88299560546875), FLOAT(-5.951999664306641), FLOAT(88.10699462890625), FLOAT(0.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniSitWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniSitWait', FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(0), INT(-20), INT(-20), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(5), INT(-20), INT(10), FLOAT(0.5999999046325684)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [INT(2), INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Van explicou a situação para Agnès e eles se', INT(10), 'separaram por enquanto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Ele então se encontrou com Bergard, e eles pegaram sua', INT(10), 'moto para os subúrbios a oeste da cidade.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41644), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41644), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<KR>Gah... Isso não é fácil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '<K>Heh. Tem um truque com esses acendedores de metal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', '<K>Você tem que fazer assim... ó. Aqui, tenta de novo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<KR>Assim... né...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41644), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41644), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41373), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41645), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(41373), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.912994384765625), FLOAT(-5.522998809814453), FLOAT(88.25497436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(39.29399108886719), FLOAT(163.56500244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.871999979019165), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.061999797821045), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("SOUND_PLAY_BGM", [INT(304), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_play_se", [INT(40161), FLOAT(-5.0), INT(1), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvMaekagamiSit', INT(-1), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(40161), FLOAT(-9.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.875), FLOAT(-5.48499870300293), FLOAT(87.69000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-23.1199951171875), FLOAT(-5.302000045776367), FLOAT(90.05999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.91699981689453), FLOAT(-5.131999969482422), FLOAT(87.68597412109375), INT(10), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Haaah, sinto que eu poderia olhar para o fogo pra sempre.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', 'Talvez seja porque deu tanto trabalho pra fazer', INT(10), 'ele pegar...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(40161), FLOAT(-14.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.25), FLOAT(-4.767000198364258), FLOAT(87.58999633789062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.3629999160766602), FLOAT(-101.14498901367188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2579998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvMaekagamiSitEnd', INT(-1), FLOAT(1.0)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiSit', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(0), INT(5), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', 'Uma das melhores partes de acampar é curtir o', INT(10), 'esforço investido em fazer as coisas funcionarem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Nesta era de conveniência, pode-se chamar a dificuldade de', INT(10), 'um tipo de luxo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<KR>Tenho que dizer, relaxar assim é diferente de quando eu', INT(10), 'tinha que acampar para os 4SPGs.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<KR>Tô começando a entender por que você insiste ', INT(10), 'tanto em viajar por aí de moto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', 'Só fico feliz que não vou mais ter que me preocupar com minha', INT(10), 'lenha molhando.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5), INT(40803), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Por que eu não fervo uma água e faço um café pra gente?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.597999572753906), FLOAT(-4.68699836730957), FLOAT(87.5479736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.010000228881836), FLOAT(-107.59698486328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7589998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5), '<#E_A#M_0#B_0>', 'A propósito, Van... Você já colocou marshmallows', INT(10), 'tostados no seu café antes?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.214996337890625), FLOAT(-4.706998825073242), FLOAT(87.49600219726562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.327999114990234), FLOAT(123.21298217773438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9010000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8009998798370361), FLOAT(1.299999713897705), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvGyuSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_6#B_0>', 'Se eu O QUÊ?! Isso parece incrível!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f7e6
    set_current_function("CN_07_01_00_END")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(304), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_07_01_00_END

    CallFunction("SOUND_PLAY_BGM", [INT(304), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f870
    set_current_function("CN_07_01_01")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(3124), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.02099609375), UNDEF(0x0), FLOAT(-4.829999923706055), UNDEF(0x0), FLOAT(87.5479736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.254999160766602), UNDEF(0x0), FLOAT(112.75997924804688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0439996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_0043', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'vis3_0054', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'vis3_0044', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'svis3_7_15', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'svis3_7_15_01', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'svis3_7_15_02', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'svis3_7_15_03', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), 'vis3_0043', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'veh5004', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e48isu00', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e48isu00', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'e48evt00', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-21.91399383544922), UNDEF(0x0), FLOAT(-5.941999435424805), UNDEF(0x0), FLOAT(87.4229736328125), UNDEF(0x0), FLOAT(321.4869384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-24.027000427246094), UNDEF(0x0), FLOAT(-5.944999694824219), UNDEF(0x0), FLOAT(87.42898559570312), UNDEF(0x0), FLOAT(44.60099792480469), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(-26.243995666503906), UNDEF(0x0), FLOAT(-5.951000213623047), UNDEF(0x0), FLOAT(87.79998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-20.27599334716797), UNDEF(0x0), FLOAT(-6.056999206542969), UNDEF(0x0), FLOAT(84.583984375), UNDEF(0x0), FLOAT(247.010986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-21.889999389648438), UNDEF(0x0), FLOAT(-5.941999435424805), UNDEF(0x0), FLOAT(87.41400146484375), UNDEF(0x0), FLOAT(321.5830078125), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-24.070999145507812), UNDEF(0x0), FLOAT(-5.941999435424805), UNDEF(0x0), FLOAT(87.39898681640625), UNDEF(0x0), FLOAT(54.2449951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-22.88299560546875), UNDEF(0x0), FLOAT(-5.951999664306641), UNDEF(0x0), FLOAT(88.10699462890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupDrinkSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36500), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(40161), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0262', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0476', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48015', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvKezuruSE', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1989998817443848), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_4#B_0>', UNDEF(0x0), 'The sweet, but slightly bitter flavor of the roasted', UNDEF(0x0), INT(10), UNDEF(0x0), 'marshmallows really elevates the coffee...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), "On such a cool night, it's like the flavors have", UNDEF(0x0), INT(10), UNDEF(0x0), 'wrapped themselves around us lonely travelers.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>Heh. I'm glad you are enjoying yourself.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.735000610351562), UNDEF(0x0), FLOAT(-5.205999374389648), UNDEF(0x0), FLOAT(88.12100219726562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.05999755859375), UNDEF(0x0), FLOAT(-5.14900016784668), UNDEF(0x0), FLOAT(88.74798583984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.83599853515625), UNDEF(0x0), FLOAT(-5.020999908447266), UNDEF(0x0), FLOAT(87.93899536132812), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "What's that you're carving? Some sort of Eastern", UNDEF(0x0), INT(10), UNDEF(0x0), 'deity?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.670997619628906), UNDEF(0x0), FLOAT(-4.951000213623047), UNDEF(0x0), FLOAT(87.718994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.570999145507812), UNDEF(0x0), FLOAT(-144.27496337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0219998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Indeed. In the Far East, these figures are believed to', UNDEF(0x0), INT(10), UNDEF(0x0), 'be on the same level as saints.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'By carving one with a clear mind, one can approach a', UNDEF(0x0), INT(10), UNDEF(0x0), 'state of zen.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The man who taught me the Kunlun style told me', UNDEF(0x0), INT(10), UNDEF(0x0), 'about it in my youth.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<KR>I'd love to sit Aaron down and have him do somethin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'like that.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.110000610351562), UNDEF(0x0), FLOAT(-4.810998916625977), UNDEF(0x0), FLOAT(87.385986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.18899917602539), UNDEF(0x0), FLOAT(136.448974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1129999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(35012), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), '...I remember you mentioned your youth yesterday.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'In your youth, huh? Kinda hard to imagine...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You really weren't kidding when you said you'd", UNDEF(0x0), INT(10), UNDEF(0x0), 'traveled across the continent.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>Heh. Indeed not. One could say that my entire life', UNDEF(0x0), INT(10), UNDEF(0x0), 'has been defined by travel.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.46399688720703), UNDEF(0x0), FLOAT(-4.856998443603516), UNDEF(0x0), FLOAT(87.51898193359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.124000549316406), UNDEF(0x0), FLOAT(-4.716999053955078), UNDEF(0x0), FLOAT(87.74398803710938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.47899627685547), UNDEF(0x0), FLOAT(-4.83599853515625), UNDEF(0x0), FLOAT(87.59500122070312), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(547), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'I come from a remote village halfway up the Solaris', UNDEF(0x0), INT(10), UNDEF(0x0), 'mountain range.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'When I was young, I was known as quite a', UNDEF(0x0), INT(10), UNDEF(0x0), 'troublemaker, always lashing out at everyone around', UNDEF(0x0), INT(10), UNDEF(0x0), 'me.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<KR>You? Of all people?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), 'Heh heh. Strange as it sounds, I was much like you.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.842994689941406), UNDEF(0x0), FLOAT(-4.77400016784668), UNDEF(0x0), FLOAT(87.63699340820312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.125), UNDEF(0x0), FLOAT(-95.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9289999008178711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "In a time of poverty and injustice, even the church's", UNDEF(0x0), INT(10), UNDEF(0x0), 'teachings seemed hollow...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_8#M_0#B[7]>', UNDEF(0x0), 'I can recall feeling trapped, sick and tired of it all. I', UNDEF(0x0), INT(10), UNDEF(0x0), 'stewed on those feelings in my isolation.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Until a merchant woman visited our village.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The tales she told of her journey across the continent', UNDEF(0x0), INT(10), UNDEF(0x0), 'fascinated me.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'That was all it took to show me how insignificant I', UNDEF(0x0), INT(10), UNDEF(0x0), 'was, and how wrong I was to lash out when I knew', UNDEF(0x0), INT(10), UNDEF(0x0), 'nothing of the world beyond my village.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.41699981689453), UNDEF(0x0), FLOAT(-4.736000061035156), UNDEF(0x0), FLOAT(87.489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.76300048828125), UNDEF(0x0), FLOAT(-5.614999771118164), UNDEF(0x0), FLOAT(90.1729736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.954994201660156), UNDEF(0x0), FLOAT(-5.049999237060547), UNDEF(0x0), FLOAT(87.98898315429688), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>It wasn't long until I left my home and journeyed", UNDEF(0x0), INT(10), UNDEF(0x0), 'across the continent, working odd jobs to support', UNDEF(0x0), INT(10), UNDEF(0x0), 'myself.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), '<K>Two years later, I met the man who would become', UNDEF(0x0), INT(10), UNDEF(0x0), 'my Kunlun master in the Ishgal Mountains.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Your master, huh? What was he like?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>He was the silent type—it was as if he had become', UNDEF(0x0), INT(10), UNDEF(0x0), 'one with nature. Truly an immeasurable man.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.47699737548828), UNDEF(0x0), FLOAT(-5.167999267578125), UNDEF(0x0), FLOAT(87.61898803710938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.541000366210938), UNDEF(0x0), FLOAT(-5.877998352050781), UNDEF(0x0), FLOAT(89.2249755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.531997680664062), UNDEF(0x0), FLOAT(-5.118000030517578), UNDEF(0x0), FLOAT(87.64498901367188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'He could be tranquil enough to communicate with', UNDEF(0x0), INT(10), UNDEF(0x0), 'the wildlife, but still merciless when it came to my', UNDEF(0x0), INT(10), UNDEF(0x0), 'training.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'He recognized the haze in my heart and straightened', UNDEF(0x0), INT(10), UNDEF(0x0), 'me out, mind and body.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "'Everything begins with understanding your own", UNDEF(0x0), INT(10), UNDEF(0x0), 'heart—you must first accept that which lies in', UNDEF(0x0), INT(10), UNDEF(0x0), "the abyss.'", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.535995483398438), UNDEF(0x0), FLOAT(-4.827999114990234), UNDEF(0x0), FLOAT(87.44598388671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.976999282836914), UNDEF(0x0), FLOAT(-64.32598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6380000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<K>That's what you said to me way back...!", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Heh. I hadn't meant to repeat his words, mind you. It", UNDEF(0x0), INT(10), UNDEF(0x0), 'gave me a good laugh when I realized what I', UNDEF(0x0), INT(10), UNDEF(0x0), 'had done.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'I wondered if my master knew then that I would one', UNDEF(0x0), INT(10), UNDEF(0x0), 'day take on a student such as yourself.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.508995056152344), UNDEF(0x0), FLOAT(-4.862998962402344), UNDEF(0x0), FLOAT(87.61199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.443998336791992), UNDEF(0x0), FLOAT(113.30599975585938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4509997367858887), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[G]#e[5]#M_0#B_0>', UNDEF(0x0), 'Surely not. I mean, how could he see so far ahead?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<K>I mean only that he was keen enough I could', UNDEF(0x0), INT(10), UNDEF(0x0), 'believe it.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>No doubt that uncannily keen eye of his prompted', UNDEF(0x0), INT(10), UNDEF(0x0), 'him to send me home shortly after I had reached an', UNDEF(0x0), INT(10), UNDEF(0x0), 'intermediate level.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'On my return, after many long years of being away,', UNDEF(0x0), INT(10), UNDEF(0x0), 'the village was attacked by bandits.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'As the village burned and I helped the people', UNDEF(0x0), INT(10), UNDEF(0x0), 'evacuate, I was overcome by a powerful emotion.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'A power that I had always sensed within myself.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Rage. An anger at myself that I never knew how to', UNDEF(0x0), INT(10), UNDEF(0x0), 'wield, or who to direct it towards.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41265), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(41178), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'Young Barkhorn', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42157), UNDEF(0x0), '<C8><S5>HRRRAAAHH!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "It wasn't until all was said and done that I recognized", UNDEF(0x0), INT(10), UNDEF(0x0), 'a monstrous roar as my own.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Suddenly, a Stigma floated above me...and 100', UNDEF(0x0), INT(10), UNDEF(0x0), 'bandits lay unconscious at my feet.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Their leader swore he would have his revenge...before', UNDEF(0x0), INT(10), UNDEF(0x0), 'a certain organization arrived.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The moment I saw the merchant woman and the', UNDEF(0x0), INT(10), UNDEF(0x0), "knights at her beck and call, I couldn't help but", UNDEF(0x0), INT(10), UNDEF(0x0), 'cry out.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'She must have known from the beginning that I', UNDEF(0x0), INT(10), UNDEF(0x0), 'would one day inherit the empty seat of the Eighth', UNDEF(0x0), INT(10), UNDEF(0x0), 'Dominion.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'No doubt that was why she had come to my village in', UNDEF(0x0), INT(10), UNDEF(0x0), 'the first place—to give me the push I needed to look', UNDEF(0x0), INT(10), UNDEF(0x0), 'outward. To grow as a person.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Later I learned that she and my master were old', UNDEF(0x0), INT(10), UNDEF(0x0), 'friends. All I could do was laugh...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'In any case, that was my second chance meeting with', UNDEF(0x0), INT(10), UNDEF(0x0), 'Her Holiness, Orestis II.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.07599639892578), UNDEF(0x0), FLOAT(-4.793998718261719), UNDEF(0x0), FLOAT(87.30099487304688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.619998931884766), UNDEF(0x0), FLOAT(-179.12396240234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.241999626159668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'The current pope of the Holy City of Arteria, home', UNDEF(0x0), INT(10), UNDEF(0x0), "to the Septian Church... I've heard she's one crazy old", UNDEF(0x0), INT(10), UNDEF(0x0), 'woman.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), '...Surely people are exaggerating, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.39899444580078), UNDEF(0x0), FLOAT(-4.833000183105469), UNDEF(0x0), FLOAT(87.62197875976562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8420000076293945), UNDEF(0x0), FLOAT(-100.10699462890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4569997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You'd think, but the reality is she sees far beyond our", UNDEF(0x0), INT(10), UNDEF(0x0), 'earthly existence.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "No doubt she's even now operating toward some", UNDEF(0x0), INT(10), UNDEF(0x0), 'unimaginable goal.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(466), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.722000122070312), UNDEF(0x0), FLOAT(-4.841999053955078), UNDEF(0x0), FLOAT(87.6719970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.541000366210938), UNDEF(0x0), FLOAT(-5.022998809814453), UNDEF(0x0), FLOAT(87.8759765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.733993530273438), UNDEF(0x0), FLOAT(-4.826999664306641), UNDEF(0x0), FLOAT(87.74798583984375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(20), UNDEF(0x0), INT(-60), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'For now, I think she has cast her gaze on the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Republic...or even the continent as a whole.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'All while considering what sort of conclusion the', UNDEF(0x0), INT(10), UNDEF(0x0), 'world will come to.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>That's...", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0476', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.763999938964844), UNDEF(0x0), FLOAT(-4.918998718261719), UNDEF(0x0), FLOAT(87.67898559570312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.517997741699219), UNDEF(0x0), FLOAT(172.69195556640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2019996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4129996299743652), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48015', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvKezuruSE', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '...But seeing as I am no longer a knight, I cannot', UNDEF(0x0), INT(10), UNDEF(0x0), 'stand by her side to offer my support.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'I must see things through in my own way. And I', UNDEF(0x0), INT(10), UNDEF(0x0), 'plan to.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'If for no other reason than that I do not want to see', UNDEF(0x0), INT(10), UNDEF(0x0), 'my students walk a path that they will come to regret.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.88299560546875), UNDEF(0x0), FLOAT(-4.805999755859375), UNDEF(0x0), FLOAT(87.22799682617188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.204999923706055), UNDEF(0x0), FLOAT(111.3389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.244999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'Huh... I feel like I just heard something important.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Regardless, you can count me should you ever', UNDEF(0x0), INT(10), UNDEF(0x0), 'need to.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.41199493408203), UNDEF(0x0), FLOAT(-4.827999114990234), UNDEF(0x0), FLOAT(87.37100219726562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.112998962402344), UNDEF(0x0), FLOAT(-4.675998687744141), UNDEF(0x0), FLOAT(86.78799438476562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.441993713378906), UNDEF(0x0), FLOAT(-4.767999649047852), UNDEF(0x0), FLOAT(87.29998779296875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B[3]>', UNDEF(0x0), "<K>I'd like to think I've made some progress over the", UNDEF(0x0), INT(10), UNDEF(0x0), 'last year.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>All thanks to Agnès, my other assistants, and', UNDEF(0x0), INT(10), UNDEF(0x0), "everyone I've met. Which of course includes you,", UNDEF(0x0), INT(10), UNDEF(0x0), 'Master.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.659996032714844), UNDEF(0x0), FLOAT(-4.818998336791992), UNDEF(0x0), FLOAT(87.47097778320312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.027000427246094), UNDEF(0x0), FLOAT(-4.697999954223633), UNDEF(0x0), FLOAT(87.60299682617188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.66199493408203), UNDEF(0x0), FLOAT(-4.800998687744141), UNDEF(0x0), FLOAT(87.43399047851562), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Even though I left you, you continued to look out for', UNDEF(0x0), INT(10), UNDEF(0x0), "me and make sure I didn't stray from my path...", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'So I want to be there for you, in whatever way I can,', UNDEF(0x0), INT(10), UNDEF(0x0), 'so that I can repay even a little of what I owe you.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.55999755859375), UNDEF(0x0), FLOAT(-4.802000045776367), UNDEF(0x0), FLOAT(87.63800048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.820999145507812), UNDEF(0x0), FLOAT(-4.708000183105469), UNDEF(0x0), FLOAT(87.64297485351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.55999755859375), UNDEF(0x0), FLOAT(-4.761999130249023), UNDEF(0x0), FLOAT(87.60299682617188), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42158), UNDEF(0x0), 'Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E[P]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[9]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42159), UNDEF(0x0), 'Heheh...', UNDEF(0x0), INT(10), UNDEF(0x0), '<w700><S5>Hahaha!', UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.826995849609375), UNDEF(0x0), FLOAT(-4.737998962402344), UNDEF(0x0), FLOAT(87.51498413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9019999504089355), UNDEF(0x0), FLOAT(-129.58197021484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8239998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8949999809265137), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.79999542236328), UNDEF(0x0), FLOAT(-4.737998962402344), UNDEF(0x0), FLOAT(87.47097778320312), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E[H]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42160), UNDEF(0x0), "Well, look at you! I wasn't away long, but you're a", UNDEF(0x0), INT(10), UNDEF(0x0), 'whole new man!', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[111111111111111111111111111111111111112]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42161), UNDEF(0x0), "Who could have guessed you'd grow so much, so", UNDEF(0x0), INT(10), UNDEF(0x0), "quickly? I'm proud to see one of my disciples finally", UNDEF(0x0), INT(10), UNDEF(0x0), 'outgrow me.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.98999786376953), UNDEF(0x0), FLOAT(-4.809999465942383), UNDEF(0x0), FLOAT(87.375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.606998443603516), UNDEF(0x0), FLOAT(118.8179931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2129998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAtamakakiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Haha... I might be your disciple, but it's not like it", UNDEF(0x0), INT(10), UNDEF(0x0), 'was official.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Guess that's just another kind of bond that's keeping", UNDEF(0x0), INT(10), UNDEF(0x0), 'me grounded in this world.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.64899444580078), UNDEF(0x0), FLOAT(-4.809999465942383), UNDEF(0x0), FLOAT(87.47097778320312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4049999713897705), UNDEF(0x0), FLOAT(-104.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6659998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[444444444444444444441]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42162), UNDEF(0x0), "Hmm. Yes. That's exactly right.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0476', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42163), UNDEF(0x0), "<K>And with that...I think I've finished.", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.52399444580078), UNDEF(0x0), FLOAT(-5.240999221801758), UNDEF(0x0), FLOAT(87.65399169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.743000030517578), UNDEF(0x0), FLOAT(155.2569580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7909998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7009999752044678), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42164), UNDEF(0x0), '<K>It does look a bit warped, though.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42165), UNDEF(0x0), '<K>Such carving is meant to invoke enlightenment, and', UNDEF(0x0), INT(10), UNDEF(0x0), "reflects on one's own heart...", UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.667999267578125), UNDEF(0x0), FLOAT(-5.046998977661133), UNDEF(0x0), FLOAT(87.42398071289062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.791000366210938), UNDEF(0x0), FLOAT(-5.215000152587891), UNDEF(0x0), FLOAT(88.4169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.787994384765625), UNDEF(0x0), FLOAT(-4.8639984130859375), UNDEF(0x0), FLOAT(87.5419921875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42166), UNDEF(0x0), 'But perhaps this is just right for me as I am now.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42167), UNDEF(0x0), 'After all, I have cast aside my original mission, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'am supporting an unofficial disciple, as it were.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.045997619628906), UNDEF(0x0), FLOAT(-4.799999237060547), UNDEF(0x0), FLOAT(87.27398681640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.02899932861328), UNDEF(0x0), FLOAT(-4.799999237060547), UNDEF(0x0), FLOAT(87.322998046875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.488998413085938), UNDEF(0x0), FLOAT(132.33795166015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.25600004196167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "Hahah... If you're saying I'm part of the reason you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'warped, then your other students are gonna give me', UNDEF(0x0), INT(10), UNDEF(0x0), 'an earful.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Still, it means a lot to have your support, Master.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.07599639892578), UNDEF(0x0), FLOAT(-4.799999237060547), UNDEF(0x0), FLOAT(87.61898803710938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.9739990234375), UNDEF(0x0), FLOAT(-95.40899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1559996604919434), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3819999694824219), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[111111111110]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(42168), UNDEF(0x0), 'I look forward to continuing our work together, Van.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The pair continued to enjoy their time together until', UNDEF(0x0), INT(10), UNDEF(0x0), 'the fire went out...', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>They then returned to the capital and Van met back', UNDEF(0x0), INT(10), UNDEF(0x0), 'up with Agnès.', UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_07_01_01

    CallFunction("EVENT_BEGIN", [INT(3124)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.02099609375), FLOAT(-4.829999923706055), FLOAT(87.5479736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.254999160766602), FLOAT(112.75997924804688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0439996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_0043'])
    CallFunction("PTRT_LOAD", [INT(1), 'vis3_0054'])
    CallFunction("PTRT_LOAD", [INT(2), 'vis3_0044'])
    CallFunction("PTRT_LOAD", [INT(3), 'svis3_7_15'])
    CallFunction("PTRT_LOAD", [INT(4), 'svis3_7_15_01'])
    CallFunction("PTRT_LOAD", [INT(5), 'svis3_7_15_02'])
    CallFunction("PTRT_LOAD", [INT(6), 'svis3_7_15_03'])
    CallFunction("PTRT_LOAD", [INT(7), 'vis3_0043'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'veh5004', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e48isu00', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'e48isu00', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'e48evt00', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-21.91399383544922), FLOAT(-5.941999435424805), FLOAT(87.4229736328125), FLOAT(321.4869384765625)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-24.027000427246094), FLOAT(-5.944999694824219), FLOAT(87.42898559570312), FLOAT(44.60099792480469)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(-26.243995666503906), FLOAT(-5.951000213623047), FLOAT(87.79998779296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-20.27599334716797), FLOAT(-6.056999206542969), FLOAT(84.583984375), FLOAT(247.010986328125)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-21.889999389648438), FLOAT(-5.941999435424805), FLOAT(87.41400146484375), FLOAT(321.5830078125)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-24.070999145507812), FLOAT(-5.941999435424805), FLOAT(87.39898681640625), FLOAT(54.2449951171875)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-22.88299560546875), FLOAT(-5.951999664306641), FLOAT(88.10699462890625), FLOAT(0.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniSitWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvHoldCupSit', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniSitWait', FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E[1]#M_0#B_0'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvHoldCupDrinkSit', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(0), INT(-20), INT(0), FLOAT(0.5999999046325684)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36500)])
    CallFunction("sound_play_se", [INT(40161), FLOAT(-14.0), INT(1), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-60.0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachEqu0262', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachEqu0476', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48015', INT(-1), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvKezuruSE', FLOAT(0.0), INT(0)])
    CallFunction("camera_distance", [FLOAT(1.1989998817443848), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(2), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_4#B_0>', 'O sabor doce, mas levemente amargo dos marshmallows', INT(10), 'tostados realmente eleva o nível do café...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_4#B_0>', 'Numa noite fria assim, é como se os sabores tivessem', INT(10), 'abraçado nós, viajantes solitários.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '<K>Heh. Fico feliz que esteja se divertindo.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.735000610351562), FLOAT(-5.205999374389648), FLOAT(88.12100219726562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-25.05999755859375), FLOAT(-5.14900016784668), FLOAT(88.74798583984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.83599853515625), FLOAT(-5.020999908447266), FLOAT(87.93899536132812), INT(3), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(5), FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'O que é isso que você está esculpindo? Algum tipo de divindade', INT(10), 'oriental?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.670997619628906), FLOAT(-4.951000213623047), FLOAT(87.718994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.570999145507812), FLOAT(-144.27496337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0219998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'De fato. No Extremo Oriente, acredita-se que essas figuras', INT(10), 'estejam no mesmo nível dos santos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', 'Ao esculpir uma com a mente limpa, pode-se aproximar de um', INT(10), 'estado de zen.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'O homem que me ensinou o estilo Kunlun me contou', INT(10), 'sobre isso na minha juventude.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<KR>Eu adoraria fazer o Aaron sentar e botar ele pra fazer algo', INT(10), 'assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-30.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.110000610351562), FLOAT(-4.810998916625977), FLOAT(87.385986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.18899917602539), FLOAT(136.448974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1129999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunction("flag", [INT(35012)])
    JumpWhenFalse("Loc_207", LoadResult(0))
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', '...Eu lembro que você mencionou sua juventude ontem.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_208')

    Label("Loc_207")

    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', 'Sua juventude, é? Meio difícil de imaginar...'])
    CallFunction("wait_prompt", [])

    Label("Loc_208")

    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'Você não estava brincando quando disse que tinha', INT(10), 'viajado pelo continente todo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '<K>Heh. De fato não. Pode-se dizer que minha vida inteira', INT(10), 'foi definida por viagens.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.46399688720703), FLOAT(-4.856998443603516), FLOAT(87.51898193359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-21.124000549316406), FLOAT(-4.716999053955078), FLOAT(87.74398803710938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.47899627685547), FLOAT(-4.83599853515625), FLOAT(87.59500122070312), INT(20), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniDetachCup', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48016', INT(1), FLOAT(1.0)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("wait", [INT(1)])
    CallFunction("SOUND_PLAY_BGM", [INT(547), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', 'Eu venho de um vilarejo remoto no meio da cordilheira', INT(10), 'de Solaris.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Quando jovem, eu era conhecido como um grande', INT(10), 'crenqueiro, sempre estourando com todo mundo ao meu', INT(10), 'redor.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_E#M_2#B_0>', '<KR>Você? Logo você?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E[5]#M_0#B_0>', 'Heh heh. Por mais estranho que pareça, eu era muito parecido com você.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.842994689941406), FLOAT(-4.77400016784668), FLOAT(87.63699340820312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.125), FLOAT(-95.37298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9289999008178711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', 'Em tempos de pobreza e injustiça, até os ensinamentos da', INT(10), 'igreja pareciam vazios...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_8#M_0#B[7]>', 'Lembro-me de me sentir preso, farto de tudo. Eu', INT(10), 'remoía esses sentimentos no meu isolamento.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0999999046325684), INT(20)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_look_dir", [INT(5), INT(10), INT(-30), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Até que uma mercadora visitou nosso vilarejo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'As histórias que ela contava de sua jornada pelo continente', INT(10), 'me fascinaram.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Foi só o que bastou para me mostrar o quão insignificante eu', INT(10), 'era, e o quanto eu errava ao me revoltar quando não sabia', INT(10), 'nada do mundo além da minha vila.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-24.41699981689453), FLOAT(-4.736000061035156), FLOAT(87.489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-26.76300048828125), FLOAT(-5.614999771118164), FLOAT(90.1729736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.954994201660156), FLOAT(-5.049999237060547), FLOAT(87.98898315429688), INT(10), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '<K>Não demorou muito até eu sair de casa e viajar', INT(10), 'pelo continente, fazendo bicos para me', INT(10), 'sustentar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B[3]>', '<K>Dois anos depois, conheci o homem que se tornaria', INT(10), 'meu mestre de Kunlun nas Montanhas Ishgal.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvSianSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<KR>Seu mestre, é? Como ele era?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '<K>Ele era do tipo caladão—era como se tivesse se tornado', INT(10), 'um com a natureza. Um homem verdadeiramente imensurável.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.47699737548828), FLOAT(-5.167999267578125), FLOAT(87.61898803710938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.541000366210938), FLOAT(-5.877998352050781), FLOAT(89.2249755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.531997680664062), FLOAT(-5.118000030517578), FLOAT(87.64498901367188), INT(10), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(5), INT(-20), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(5), '<#E_8#M_0#B_0>', 'Ele conseguia ser tranquilo o bastante para se comunicar com', INT(10), 'a vida selvagem, mas impiedoso quando se tratava do meu', INT(10), 'treinamento.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', 'Ele reconheceu a névoa em meu coração e me', INT(10), 'colocou nos eixos, mente e corpo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_0#B_0>', "'Tudo começa compreendendo o seu próprio", INT(10), 'coração—primeiro você deve aceitar aquilo que reside no', INT(10), "abismo.'"])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.535995483398438), FLOAT(-4.827999114990234), FLOAT(87.44598388671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.976999282836914), FLOAT(-64.32598876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6380000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(5), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvSianSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Foi isso que você me disse lá atrás...!'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Heh. Eu não tinha a intenção de repetir as palavras dele, veja bem. Eu', INT(10), 'dei uma boa risada quando percebi o que', INT(10), 'tinha feito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Eu me perguntei se meu mestre sabia na época que um dia eu', INT(10), 'aceitaria um aluno como você.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.508995056152344), FLOAT(-4.862998962402344), FLOAT(87.61199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.443998336791992), FLOAT(113.30599975585938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4509997367858887), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48016', INT(0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E[G]#e[5]#M_0#B_0>', 'Certamente não. Digo, como ele poderia ver tão longe no futuro?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_8#M_0#B_0>', '<K>Só quero dizer que ele era perspicaz o bastante para eu', INT(10), 'acreditar nisso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '<K>Sem dúvida, aquele olho estranhamente perspicaz dele o levou', INT(10), 'a me mandar para casa logo após eu atingir um', INT(10), 'nível intermediário.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'No meu retorno, após muitos longos anos fora,', INT(10), 'o vilarejo foi atacado por bandidos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Enquanto a vila queimava e eu ajudava as pessoas a', INT(10), 'evacuar, fui tomado por uma emoção poderosa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Um poder que eu sempre senti dentro de mim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Fúria. Uma raiva de mim mesmo que nunca soube como', INT(10), 'controlar, ou para quem direcionar.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41265), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', FLOAT(1.5), INT(41178), FLOAT(0.0), FLOAT(0.1499999761581421), FLOAT(0.0), FLOAT(1.1999998092651367)])
    CallFunction("chr_set_display_name", [INT(5), 'Jovem Barkhorn'])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', INT(11), INT(42157), '<C8><S5>HRRRAAAHH!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(5), ''])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Só depois que tudo acabou foi que reconheci', INT(10), 'aquele rugido monstruoso como sendo meu.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'De repente, um Estigma flutuava acima de mim... e 100', INT(10), 'bandidos estavam inconscientes aos meus pés.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'O líder deles jurou que teria sua vingança... antes', INT(10), 'que uma certa organização chegasse.'])
    CallFunction("wait_prompt", [])
    CallFunction("PTRT_SHOW", [INT(2), INT(0), FLOAT(1.0999999046325684), INT(25)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'No momento em que vi a mulher mercadora e os', INT(10), 'cavaleiros ao seu dispor, não consegui evitar um', INT(10), 'grito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Ela devia saber desde o começo que eu', INT(10), 'um dia herdaria o assento vazio do Oitavo', INT(10), 'Domínio.'])
    CallFunction("wait_prompt", [])
    CallFunction("PTRT_SHOW", [INT(7), INT(1), FLOAT(1.0999999046325684), INT(20)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Sem dúvida foi por isso que ela veio ao meu vilarejo,', INT(10), 'para começar—para me dar o empurrão que eu precisava para olhar', INT(10), 'para fora. Para crescer como pessoa.'])
    CallFunction("wait_prompt", [])
    CallFunction("PTRT_ERASE", [INT(7), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Mais tarde descobri que ela e meu mestre eram velhos', INT(10), 'amigos. Tudo que pude fazer foi rir...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'De qualquer forma, esse foi meu segundo encontro casual com', INT(10), 'Sua Santidade, Orestis II.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PTRT_ERASE", [INT(2), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.07599639892578), FLOAT(-4.793998718261719), FLOAT(87.30099487304688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.619998931884766), FLOAT(-179.12396240234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.241999626159668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_HEAD_NO", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_2#B_0>', 'A atual papa da Cidade Sagrada de Arteria, lar', INT(10), 'da Igreja Septiana... Ouvi dizer que ela é uma velha', INT(10), 'maluca.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_A#M_2#B_0>', '...Com certeza o pessoal tá exagerando, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.39899444580078), FLOAT(-4.833000183105469), FLOAT(87.62197875976562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8420000076293945), FLOAT(-100.10699462890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4569997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'É o que se pensa, mas a realidade é que ela vê muito além da nossa', INT(10), 'existência terrena.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', 'Sem dúvida ela está, agora mesmo, agindo em prol de algum', INT(10), 'objetivo inimaginável.'])
    CallFunction("wait_prompt", [])
    CallFunction("SOUND_PLAY_BGM", [INT(466), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.722000122070312), FLOAT(-4.841999053955078), FLOAT(87.6719970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.541000366210938), FLOAT(-5.022998809814453), FLOAT(87.8759765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.733993530273438), FLOAT(-4.826999664306641), FLOAT(87.74798583984375), INT(20), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(5), INT(20), INT(-60), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', 'Por enquanto, acho que ela lançou seu olhar na', INT(10), 'República... ou até mesmo no continente como um todo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(5), INT(15), INT(-40), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', 'Tudo isso enquanto considera a que tipo de conclusão o', INT(10), 'mundo chegará.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<KR>Isso é...'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-60.0), INT(0)])
    CallFunction("PTRT_SHOW", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(5), INT(2), 'AniSitWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48016', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachEqu0476', INT(-1), FLOAT(1.0)])
    CallFunction("PTRT_SHOW", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("PTRT_SHOW", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("PTRT_SHOW", [INT(6), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("PTRT_ERASE", [INT(3), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(4), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(5), FLOAT(0.0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.763999938964844), FLOAT(-4.918998718261719), FLOAT(87.67898559570312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.517997741699219), FLOAT(172.69195556640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2019996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4129996299743652), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48015', INT(0), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvKezuruSE', FLOAT(0.0), INT(0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-12.0), FLOAT(0.5)])
    CallFunction("PTRT_ERASE", [INT(6), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', '...Mas, visto que não sou mais um cavaleiro, não posso', INT(10), 'ficar ao lado dela para oferecer meu apoio.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', 'Devo ver as coisas até o fim do meu jeito. E eu', INT(10), 'planejo fazer isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', 'Nem que seja apenas porque não quero ver', INT(10), 'meus alunos trilhando um caminho do qual se arrependerão.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_voice_volume", [INT(22), FLOAT(-20.0), FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.88299560546875), FLOAT(-4.805999755859375), FLOAT(87.22799682617188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.204999923706055), FLOAT(111.3389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.244999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_2#B_0>', 'Hã... Sinto que acabei de ouvir algo importante.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTemuneSit', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'De qualquer forma, você pode contar comigo caso', INT(10), 'precise.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.41199493408203), FLOAT(-4.827999114990234), FLOAT(87.37100219726562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-21.112998962402344), FLOAT(-4.675998687744141), FLOAT(86.78799438476562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.441993713378906), FLOAT(-4.767999649047852), FLOAT(87.29998779296875), INT(20), INT(3), INT(-1)])
    CallFunction("terminate", [INT(65535), INT(245)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48016', INT(1), FLOAT(1.0)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(5), '#E_E#M_2#B_0'])
    CallFunction("EMO_PA", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B[3]>', '<K>Gosto de pensar que fiz algum progresso durante o', INT(10), 'último ano.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', '<K>Tudo graças à Agnès, meus outros assistentes e', INT(10), 'todos que conheci. O que, claro, inclui você,', INT(10), 'Mestre.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.659996032714844), FLOAT(-4.818998336791992), FLOAT(87.47097778320312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-23.027000427246094), FLOAT(-4.697999954223633), FLOAT(87.60299682617188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.66199493408203), FLOAT(-4.800998687744141), FLOAT(87.43399047851562), INT(10), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTemuneSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'Mesmo eu tendo te deixado, você continuou cuidando de', INT(10), 'mim para garantir que eu não me desviasse do meu caminho...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', 'Então quero estar lá por você, da maneira que puder,', INT(10), 'para que eu possa retribuir nem que seja um pouco do que te devo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-24.55999755859375), FLOAT(-4.802000045776367), FLOAT(87.63800048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.820999145507812), FLOAT(-4.708000183105469), FLOAT(87.64297485351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-24.55999755859375), FLOAT(-4.761999130249023), FLOAT(87.60299682617188), INT(20), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E_E#M_2#B_0>', INT(11), INT(42158), 'Van...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(5), '#E[P]#M_0#B_0'])
    CallFunction("EMO_TEN", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(5), '#E[9]#M_0#B_0'])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.8999998569488525)])
    CallFunction("chr_look_dir", [INT(5), INT(-10), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(5), '<#E[9]#M_4#B_0>', INT(11), INT(42159), 'Heheh...', INT(10), '<w700><S5>Hahaha!'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.826995849609375), FLOAT(-4.737998962402344), FLOAT(87.51498413085938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.9019999504089355), FLOAT(-129.58197021484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8239998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8949999809265137), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.79999542236328), FLOAT(-4.737998962402344), FLOAT(87.47097778320312), INT(20), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(5), '#E[H]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(5), INT(40), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', INT(11), INT(42160), 'Bem, olhe só pra você! Não fiquei fora por muito tempo, mas você é um', INT(10), 'homem totalmente novo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[111111111111111111111111111111111111112]#M_0#B_0>', INT(11), INT(42161), 'Quem imaginaria que você cresceria tanto, tão', INT(10), 'rápido? Estou orgulhoso de ver um dos meus discípulos finalmente', INT(10), 'me superar.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.98999786376953), FLOAT(-4.809999465942383), FLOAT(87.375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.606998443603516), FLOAT(118.8179931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2129998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvAtamakakiSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Haha... Posso ser seu discípulo, mas não é como se', INT(10), 'fosse oficial.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'Acho que é apenas outro tipo de laço que está me mantendo', INT(10), 'com os pés no chão neste mundo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.64899444580078), FLOAT(-4.809999465942383), FLOAT(87.47097778320312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.4049999713897705), FLOAT(-104.10198974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6659998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E[444444444444444444441]#M_0#B_0>', INT(11), INT(42162), 'Hum. Sim. É exatamente isso.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(5), INT(-20), INT(20), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(5), INT(2), 'AniSitWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEv48016', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachEqu0476', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', INT(11), INT(42163), '<K>E com isso... acho que terminei.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-23.52399444580078), FLOAT(-5.240999221801758), FLOAT(87.65399169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.743000030517578), FLOAT(155.2569580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7909998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7009999752044678), INT(10), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', INT(11), INT(42164), '<K>Embora pareça um pouco torto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', INT(11), INT(42165), '<K>Tal escultura destina-se a invocar a iluminação, e', INT(10), 'reflete o próprio coração...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.667999267578125), FLOAT(-5.046998977661133), FLOAT(87.42398071289062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.791000366210938), FLOAT(-5.215000152587891), FLOAT(88.4169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-23.787994384765625), FLOAT(-4.8639984130859375), FLOAT(87.5419921875), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', INT(11), INT(42166), 'Mas talvez isso seja o ideal para mim como sou agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', INT(11), INT(42167), 'Afinal, deixei de lado minha missão original e', INT(10), 'estou apoiando um discípulo não oficial, por assim dizer.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.045997619628906), FLOAT(-4.799999237060547), FLOAT(87.27398681640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.02899932861328), FLOAT(-4.799999237060547), FLOAT(87.322998046875), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.488998413085938), FLOAT(132.33795166015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.25600004196167), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', 'Hahah... Se está dizendo que sou parte da razão de você estar', INT(10), 'torto, seus outros alunos vão me dar', INT(10), 'uma bronca.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'Ainda assim, significa muito ter seu apoio, Mestre.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-24.07599639892578), FLOAT(-4.799999237060547), FLOAT(87.61898803710938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.9739990234375), FLOAT(-95.40899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1559996604919434), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3819999694824219), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E[111111111110]#M_0#B_0>', INT(11), INT(42168), 'Estou ansioso para continuarmos nosso trabalho juntos, Van.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>A dupla continuou aproveitando o tempo juntos até', INT(10), 'o fogo se apagar...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Eles então retornaram à capital e Van se encontrou', INT(10), 'novamente com Agnès.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33608
    set_current_function("CN_07_01_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_07_01_01_END

    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    CallFunction("ConnectEnd", [INT(13)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33671
    set_current_function("ST_Town")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(9002), UNDEF(0x0), FLOAT(-70.0), UNDEF(0x0)],
    )

#Instructions ST_Town

    CallFunction("ST_PLAY", [INT(9002), FLOAT(-70.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()