from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m3200",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_02B_0004",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0006_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0006_2",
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
	name= "CN_31_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_31_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_31_02_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_31_02_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_31_02_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_31_02_02_END",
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
	name= "EVENT_END_RIDE_CAR",
	input_args  = [UNDEF(0x1)],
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
	name= "EV_03B_08_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_11_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_11_00_CAR_CAMERA_FIX",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_11_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_12_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_12_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_15_09",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_15_09_END",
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
	name= "HELP_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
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
	name= "MP_SPOT_211",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MP_SPOT_214",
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
	name= "QSK201_06_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK201_06_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK201_06_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK201_06_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_03_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSK302_04_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM005_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM005_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM005_00_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM005_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM005_00_01_END",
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
	name= "SB_02B_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02B_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SHOW_EYECATCH",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "ST_Fog_Always1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always4",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always5",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always6",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always7",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Always8",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Event1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Fog_Event2",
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
	name= "TK_npc_setting_VEHICLE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TU_02B_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TU_02B_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TU_EVENT_END_FOOTER",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TU_EVENT_END_HEADER",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "UI_ROUTE_END",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "YR_CH_BTL_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "YR_CH_BTL_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "YR_CH_BTL_01_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "YR_CH_BTL_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "YR_CH_BTL_01_01_END",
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
	name= "camera_follow_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_follow_chr_offset",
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
	name= "camera_rotate_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_set_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_shadow_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_wind_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_setup_vehicle",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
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
	name= "event_is_seamless_end",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_load_anime_clip",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_reset_allskip",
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
	name= "game_set_shard_search_chr_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_set_vehicle_arrange_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "map_obj_set_alpha",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "map_set_heat_haze",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_particle_fog_alpha",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_particle_fog_enable",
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
	name= "portrait_hide",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "portrait_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "ui_close_help",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_is_help_unlock",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "ui_show_help",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(-1.0), FLOAT(-1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_wait_button",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1005)],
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
#original file addr: 0x220e0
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
#original file addr: 0x220f2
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
#original file addr: 0x22108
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
#original file addr: 0x2211e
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
#original file addr: 0x22139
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
#original file addr: 0x2214f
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
#original file addr: 0x22165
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
#original file addr: 0x2218f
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
#original file addr: 0x221b4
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
#original file addr: 0x221cf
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
#original file addr: 0x221ea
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
#original file addr: 0x2220f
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
#original file addr: 0x2222f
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
#original file addr: 0x22259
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
#original file addr: 0x22274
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
#original file addr: 0x222a8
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
#original file addr: 0x222d2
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
#original file addr: 0x222e8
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
#original file addr: 0x22303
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
#original file addr: 0x22323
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
#original file addr: 0x2234d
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
#original file addr: 0x22377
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
#original file addr: 0x2238d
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
#original file addr: 0x223b2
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
#original file addr: 0x223d7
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
#original file addr: 0x22406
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
#original file addr: 0x22435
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
#original file addr: 0x22464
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
#original file addr: 0x22489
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
#original file addr: 0x224ae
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
#original file addr: 0x224c9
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
#original file addr: 0x224df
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
#original file addr: 0x22504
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
#original file addr: 0x22529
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
#original file addr: 0x2253f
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
#original file addr: 0x2254c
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
#original file addr: 0x2256c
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
#original file addr: 0x225a5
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
#original file addr: 0x225c0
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
#original file addr: 0x225d2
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
#original file addr: 0x225ed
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
#original file addr: 0x22603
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
#original file addr: 0x22610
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
#original file addr: 0x22635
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
#original file addr: 0x2264c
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
#original file addr: 0x22662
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
#original file addr: 0x22678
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
#original file addr: 0x22693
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
#original file addr: 0x226bd
    set_current_function("map_obj_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_alpha

    Command("Cmd_map_19", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x226e2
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
#original file addr: 0x226fd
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
#original file addr: 0x22718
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
#original file addr: 0x2272a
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
#original file addr: 0x22740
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
#original file addr: 0x22756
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
#original file addr: 0x2276c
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
#original file addr: 0x22791
    set_current_function("map_set_particle_fog_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(53), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_particle_fog_enable

    Command("Cmd_map_35", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x227ac
    set_current_function("map_set_particle_fog_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(54), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_particle_fog_alpha

    Command("Cmd_map_36", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x227d1
    set_current_function("map_set_heat_haze")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(99), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_heat_haze

    Command("Cmd_map_63", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2280f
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
#original file addr: 0x2282a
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
#original file addr: 0x2284f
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
#original file addr: 0x2286f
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
#original file addr: 0x2288f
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
#original file addr: 0x228a5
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
#original file addr: 0x228c0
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
#original file addr: 0x228e0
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
#original file addr: 0x228fb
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
#original file addr: 0x22916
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
#original file addr: 0x2292c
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
#original file addr: 0x22960
    set_current_function("EMO_PA")
    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2299f
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x229de
    set_current_function("EMO_TEN")
    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22a1d
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22a5c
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
#original file addr: 0x22a8b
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
#original file addr: 0x22ab0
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
#original file addr: 0x22ad5
    set_current_function("chr_setup_vehicle")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(184), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_setup_vehicle

    Command("Cmd_characters_B8", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22af5
    set_current_function("chr_set_shadow_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_shadow_offset

    Command("Cmd_characters_C7", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22b10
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
#original file addr: 0x22b27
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
#original file addr: 0x22b42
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
#original file addr: 0x22b5d
    set_current_function("camera_rotate_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate_chr

    Command("Cmd_camera_11", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22b91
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
#original file addr: 0x22bcf
    set_current_function("camera_follow_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr

    Command("Cmd_camera_20", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22bfe
    set_current_function("camera_follow_chr_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_offset

    Command("Cmd_camera_22", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22c2d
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
#original file addr: 0x22c4d
    set_current_function("ST_PLAY")
    add_struct(
	id = 177,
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
#original file addr: 0x22c9d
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
#original file addr: 0x22cbc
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
#original file addr: 0x22ce3
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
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
#original file addr: 0x22d44
    set_current_function("EVENT_END_RIDE_CAR")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndRideCar', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_END_RIDE_CAR

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunctionFromAnotherScript("system", "OnEventEndRideCar", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22d72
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
#original file addr: 0x22d8a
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
#original file addr: 0x22dae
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
#original file addr: 0x22dc6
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
#original file addr: 0x22dde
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
#original file addr: 0x22deb
    set_current_function("event_reset_allskip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

#Instructions event_reset_allskip

    Command("Cmd_event_1B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22df8
    set_current_function("event_is_seamless_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(51), UNDEF(0x0)],
    )

#Instructions event_is_seamless_end

    Command("Cmd_event_33", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22e01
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
#original file addr: 0x22e21
    set_current_function("event_load_anime_clip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

#Instructions event_load_anime_clip

    Command("Cmd_event_1E", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22e2e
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
#original file addr: 0x22e49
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
#original file addr: 0x22e56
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
#original file addr: 0x22e6c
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
#original file addr: 0x22e82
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
#original file addr: 0x22ea7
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
#original file addr: 0x22ec7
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
#original file addr: 0x22ef1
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
#original file addr: 0x22f07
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
#original file addr: 0x22f19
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
#original file addr: 0x22f2b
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
#original file addr: 0x22f50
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
#original file addr: 0x22f7f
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
#original file addr: 0x22fa4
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
#original file addr: 0x22fec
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
#original file addr: 0x23043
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
#original file addr: 0x2306d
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
#original file addr: 0x23088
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
#original file addr: 0x230ad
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
#original file addr: 0x230ed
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
#original file addr: 0x23121
    set_current_function("portrait_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_release

    Command("Cmd_portraits_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23137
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
#original file addr: 0x2314d
    set_current_function("portrait_hide")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_hide

    Command("Cmd_portraits_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23163
    set_current_function("portrait_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_color

    Command("Cmd_portraits_04", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23192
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
#original file addr: 0x231b7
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
#original file addr: 0x231e1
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
#original file addr: 0x2320b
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
#original file addr: 0x23221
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
#original file addr: 0x23241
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
#original file addr: 0x2325c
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
#original file addr: 0x23295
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
#original file addr: 0x232ba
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
#original file addr: 0x232d1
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
#original file addr: 0x232ec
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
#original file addr: 0x23302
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
#original file addr: 0x23322
    set_current_function("ui_wait_button")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_wait_button

    Command("Cmd_ui_0B", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23347
    set_current_function("ui_show_help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_show_help

    Command("Cmd_ui_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23367
    set_current_function("ui_close_help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

#Instructions ui_close_help

    Command("Cmd_ui_17", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23374
    set_current_function("ui_is_help_unlock")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_is_help_unlock

    Command("Cmd_Auto_Fix_23_39", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23386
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
#original file addr: 0x233bf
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
#original file addr: 0x233d5
    set_current_function("game_set_vehicle_arrange_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(53), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_set_vehicle_arrange_pos

    Command("Cmd_Auto_Fix_28_53", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x233ff
    set_current_function("CROSS_FADE")
    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 169,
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
#original file addr: 0x2343f
    set_current_function("DOF_ON")
    add_struct(
	id = 212,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 215,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 215,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 211,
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
#original file addr: 0x234ed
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
#original file addr: 0x23523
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
#original file addr: 0x23559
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
#original file addr: 0x2358f
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 126,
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
#original file addr: 0x235d8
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
#original file addr: 0x24561
    set_current_function("CHR_SHOW")
    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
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
#original file addr: 0x245a0
    set_current_function("CHR_ERASE")
    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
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
#original file addr: 0x245df
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 201,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24621
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 206,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 208,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 204,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 204,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 207,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 207,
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
#original file addr: 0x2470c
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 204,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2473c
    set_current_function("UI_ROUTE_END")
    add_struct(
	id = 201,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

    add_struct(
	id = 205,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 208,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 204,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 225,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 228,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 202,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 203,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions UI_ROUTE_END

    CallFunction("portrait_create", [INT(30), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    CallFunction("portrait_set_color", [INT(30), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("portrait_set_alpha", [INT(30), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("ui_chapter_name_visual", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [LoadVar("PARAM_2")])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_hide", [INT(30)])
    CallFunction("portrait_release", [INT(30)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x248d3
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x248f8
    set_current_function("MAPOBJ_ENABLE")
    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_ENABLE

    CallFunction("map_obj_reset_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2491d
    set_current_function("REINIT_MAPOBJ_GROUP_LOAD")
    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_LOAD

    CallFunction("map_group_reset_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2493c
    set_current_function("REINIT_MAPOBJ_GROUP_NOLOAD")
    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_NOLOAD

    CallFunction("map_group_set_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2495b
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 201,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 201,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 201,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 201,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 206,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 208,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 204,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 203,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_45", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_46')

    Label("Loc_45")

    JumpWhenFalse("Loc_47", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_46')

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_46')

    Label("Loc_48")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_46")

    CallFunction("portrait_set_pos", [INT(30), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("portrait_set_alpha", [INT(30), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_release", [INT(30)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24bb5
    set_current_function("HELP_SHOW")
    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 227,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 227,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 227,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 216,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 229,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 230,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 229,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 230,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 229,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 230,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 226,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 216,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 210,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions HELP_SHOW

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_49", isfalse(LoadResult(0)))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_49")

    JumpWhenFalse("Loc_50", and_(LoadVar("PARAM_0"), INT(16)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_3")])
    AssignVar("VAR_4", LoadResult(0))
    AssignVar("VAR_5", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_2")])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), or3(TopVar("VAR_5"), LoadResult(0))))
    AssignVar("VAR_5", equal(LoadVar("PARAM_1"), INT(0)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_1")])
    JumpWhenFalse("Loc_50", or2(TopVar("VAR_4"), or3(TopVar("VAR_5"), LoadResult(0))))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_50")

    JumpWhenFalse("Loc_51", isfalse(and_(LoadVar("PARAM_0"), INT(1))))
    CallFunction("sound_play_se", [INT(40460), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])

    Label("Loc_51")

    JumpWhenFalse("Loc_52", and_(LoadVar("PARAM_0"), INT(2)))
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_52")

    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("flag", [INT(3)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_53", isfalse(and_(LoadVar("PARAM_0"), INT(4))))
    CallFunction("set_flag", [INT(3)])

    Label("Loc_53")

    CallFunction("ui_show_help", [LoadVar("PARAM_3"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])
    JumpWhenFalse("Loc_54", LoadVar("PARAM_2"))
    CallFunction("ui_show_help", [LoadVar("PARAM_2"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_54")

    JumpWhenFalse("Loc_55", LoadVar("PARAM_1"))
    CallFunction("ui_show_help", [LoadVar("PARAM_1"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_55")

    CallFunction("ui_close_help", [])
    JumpWhenFalse("Loc_56", and_(LoadVar("PARAM_0"), INT(2)))
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", LoadVar("VAR_4"))
    CallFunction("set_flag", [INT(3)])
    JUMP('Loc_58')

    Label("Loc_57")

    CallFunction("reset_flag", [INT(3)])

    Label("Loc_58")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24ef6
    set_current_function("TU_EVENT_END_HEADER")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions TU_EVENT_END_HEADER

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunction("event_is_seamless_end", [])
    JumpWhenFalse("Loc_59", isfalse(LoadResult(0)))
    CallFunction("fade_out", [INT(0), INT(0), FLOAT(0.2999999523162842), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_60')

    Label("Loc_59")

    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.2999999523162842), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])

    Label("Loc_60")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24ff3
    set_current_function("TU_EVENT_END_FOOTER")
    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd2', UNDEF(0x0)],
    )

#Instructions TU_EVENT_END_FOOTER

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(2)])
    CallFunctionFromAnotherScript("system", "OnEventEnd2", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25032
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 153,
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
#original file addr: 0x250c9
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 157,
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
#original file addr: 0x25149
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
#original file addr: 0x25168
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
#original file addr: 0x25187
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
#original file addr: 0x251a6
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
#original file addr: 0x251c7
    set_current_function("CHR_SET_CAR_RIDE")
    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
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
#original file addr: 0x25287
    set_current_function("Init")
    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = ['t_mon_m3200', UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = ['t_npc_m3200', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_m3200'])
    CallFunction("map_load_npc_table", ['t_npc_m3200'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x252ba
    set_current_function("Reinit")
    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2845), UNDEF(0x0)],
    )

    add_struct(
	id = 216,
	nb_sth1 = 0x0,
	array2 = [INT(2845), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2846), UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2847), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunction("map_set_heal_obj", ['HealObj00', INT(0), INT(2845), INT(0)])
    CallFunction("set_flag", [INT(2845)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(0), INT(2846), INT(0)])
    CallFunction("map_set_heal_obj", ['HealObj02', INT(0), INT(2847), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2537a
    set_current_function("LPST_setting")
    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_61", LoadResult(0))

    Label("Loc_61")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2539f
    set_current_function("OBJECT_setting")
    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(32297), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_3', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2', UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(32275), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_3', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_3', UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(32291), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(32297), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_3', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2', UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(32275), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_3', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_3', UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(32291), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_62", LoadResult(0))
    CallFunction("flag", [INT(32297)])
    JumpWhenFalse("Loc_63", LoadResult(0))
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['stop_fog_3'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['stop_fog_1'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['stop_fog_2'])
    JUMP('Loc_64')

    Label("Loc_63")

    CallFunction("flag", [INT(32275)])
    JumpWhenFalse("Loc_65", LoadResult(0))
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['stop_fog_2'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['stop_fog_1'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['stop_fog_3'])
    JUMP('Loc_64')

    Label("Loc_65")

    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['stop_fog_1'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['stop_fog_2'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['stop_fog_3'])

    Label("Loc_64")

    CallFunction("flag", [INT(32291)])
    JumpWhenFalse("Loc_66", LoadResult(0))
    CallFunction("MAPOBJ_ENABLE", ['PhantomTower'])
    JUMP('Loc_62')

    Label("Loc_66")

    CallFunction("MAPOBJ_DISABLE", ['PhantomTower'])

    Label("Loc_62")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2550e
    set_current_function("TK_npc_setting_VEHICLE")
    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions TK_npc_setting_VEHICLE

    CallFunction("chr_setup_vehicle", [INT(65534), INT(65535), or1(INT(1), INT(2))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2553f
    set_current_function("EV_03B_08_01")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(816), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-226.77294921875), UNDEF(0x0), FLOAT(17.597000122070312), UNDEF(0x0), FLOAT(-198.386962890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-218.38494873046875), UNDEF(0x0), FLOAT(18.40899658203125), UNDEF(0x0), FLOAT(-219.3399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 189,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 189,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2_08', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2_09', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(700.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 211,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 217,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 217,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-231.2099609375), UNDEF(0x0), FLOAT(19.477996826171875), UNDEF(0x0), FLOAT(-200.7550048828125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42122), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42174), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2_08', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = ['stop_fog_2_09', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42122), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42174), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1228.24560546875), UNDEF(0x0), FLOAT(117.61099243164062), UNDEF(0x0), FLOAT(1198.0166015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.744998931884766), UNDEF(0x0), FLOAT(-39.998992919921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1027.14501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1037.14501953125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = ['PhantomTower', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_08_01

    CallFunction("EVENT_BEGIN", [INT(816)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-226.77294921875), FLOAT(17.597000122070312), FLOAT(-198.386962890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-218.38494873046875), FLOAT(18.40899658203125), FLOAT(-219.3399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("MAPOBJ_ENABLE", ['PhantomTower'])
    CallFunction("map_obj_set_alpha", ['PhantomTower', FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("map_set_particle_fog_enable", ['stop_fog_2_08', INT(1)])
    CallFunction("map_set_particle_fog_enable", ['stop_fog_2_09', INT(1)])
    CallFunction("map_set_particle_fog_alpha", ['stop_fog_2_08', FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("map_set_particle_fog_alpha", ['stop_fog_2_09', FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(700.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("set_game_speed", [FLOAT(20.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [INT(10)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-231.2099609375), FLOAT(19.477996826171875), FLOAT(-200.7550048828125), INT(10), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("sound_play_se", [INT(42012), FLOAT(3.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42122), FLOAT(3.0), INT(1), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42174), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("map_set_particle_fog_alpha", ['stop_fog_2_08', FLOAT(0.0), FLOAT(4.0), INT(2)])
    CallFunction("map_set_particle_fog_alpha", ['stop_fog_2_09', FLOAT(0.0), FLOAT(4.0), INT(2)])
    CallFunction("sound_stop_se", [INT(42012), INT(5)])
    CallFunction("sound_stop_se", [INT(42122), INT(5)])
    CallFunction("sound_stop_se", [INT(42174), INT(5)])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1228.24560546875), FLOAT(117.61099243164062), FLOAT(1198.0166015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.744998931884766), FLOAT(-39.998992919921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1027.14501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1037.14501953125), INT(10), INT(0), INT(-1)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("map_obj_set_alpha", ['PhantomTower', FLOAT(1.0), FLOAT(3.0), INT(0)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b63
    set_current_function("EV_03B_08_01_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_08_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25b87
    set_current_function("EV_03B_11_00_CAR_CAMERA_FIX")
    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 232,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions EV_03B_11_00_CAR_CAMERA_FIX


    Label("Loc_68")

    JumpWhenFalse("Loc_67", INT(1))
    CallFunction("camera_rotate_chr", [INT(65534), LoadVar("PARAM_1"), LoadVar("PARAM_0"), FLOAT(-0.0), FLOAT(0.04999999701976776), INT(3), INT(-1)])
    CallFunction("wait_f", [INT(1)])
    JUMP('Loc_68')

    Label("Loc_67")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25bee
    set_current_function("EV_03B_11_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(822), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(602.73193359375), UNDEF(0x0), FLOAT(2.3479995727539062), UNDEF(0x0), FLOAT(-508.89599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4800000190734863), UNDEF(0x0), FLOAT(-53.279998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.531999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh0107', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(605.48486328125), UNDEF(0x0), FLOAT(1.8429999351501465), UNDEF(0x0), FLOAT(-514.474853515625), UNDEF(0x0), FLOAT(311.719970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.300998687744141), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-0.08399999141693115), UNDEF(0x0), FLOAT(1.6239995956420898), UNDEF(0x0), FLOAT(-1.251999855041504), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-4.319999694824219), UNDEF(0x0), FLOAT(202.07196044921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.738999843597412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-48.279998779296875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), 'EV_03B_11_00_CAR_CAMERA_FIX', UNDEF(0x0), FLOAT(-4.319999694824219), UNDEF(0x0), FLOAT(202.07196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 198,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "The sandstorm's completely disappeared... Probably", UNDEF(0x0), INT(10), UNDEF(0x0), 'only got about four and a half hours left.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Sounds right to me. Considering the time it'll take to", UNDEF(0x0), INT(10), UNDEF(0x0), 'get back, though, we might be cutting it close.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.4490000009536743), UNDEF(0x0), FLOAT(1.4759998321533203), UNDEF(0x0), FLOAT(-1.4099998474121094), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-7.19999885559082), UNDEF(0x0), FLOAT(143.6719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.867999792098999), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), 'EV_03B_11_00_CAR_CAMERA_FIX', UNDEF(0x0), FLOAT(-7.19999885559082), UNDEF(0x0), FLOAT(143.6719970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-1181.18701171875), UNDEF(0x0), FLOAT(126.54598999023438), UNDEF(0x0), FLOAT(1125.39599609375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Thank goodness we can see where we're headed.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.06399998068809509), UNDEF(0x0), FLOAT(1.565999984741211), UNDEF(0x0), FLOAT(0.4490000009536743), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-2.239999771118164), UNDEF(0x0), FLOAT(0.7519998550415039), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9930000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50000.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 224,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), 'EV_03B_11_00_CAR_CAMERA_FIX', UNDEF(0x0), FLOAT(-2.239999771118164), UNDEF(0x0), FLOAT(0.7519998550415039), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-1181.18701171875), UNDEF(0x0), FLOAT(126.54598999023438), UNDEF(0x0), FLOAT(1125.39599609375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1181.18701171875), UNDEF(0x0), FLOAT(126.54598999023438), UNDEF(0x0), FLOAT(1125.39599609375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-1181.18701171875), UNDEF(0x0), FLOAT(126.54598999023438), UNDEF(0x0), FLOAT(1125.39599609375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0><K>', UNDEF(0x0), "It looks like the tower's being concealed by some sort", UNDEF(0x0), INT(10), UNDEF(0x0), 'of optical camouflage technology.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0><K>', UNDEF(0x0), 'At our current speed, we should arrive in', UNDEF(0x0), INT(10), UNDEF(0x0), 'approximately thirty minutes.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-0.4429999589920044), UNDEF(0x0), FLOAT(1.5709996223449707), UNDEF(0x0), FLOAT(-0.39499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-8.319999694824219), UNDEF(0x0), FLOAT(227.23199462890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1569995880126953), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 224,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), 'EV_03B_11_00_CAR_CAMERA_FIX', UNDEF(0x0), FLOAT(-8.319999694824219), UNDEF(0x0), FLOAT(227.23199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'This area is known to be populated by some rather', UNDEF(0x0), INT(10), UNDEF(0x0), "large monsters. I imagine we'll have a few encounters", UNDEF(0x0), INT(10), UNDEF(0x0), 'on our way.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_11_00

    CallFunction("EVENT_BEGIN", [INT(822)])
    CallFunction("camera_lookat", [FLOAT(602.73193359375), FLOAT(2.3479995727539062), FLOAT(-508.89599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.4800000190734863), FLOAT(-53.279998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.531999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh0107', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_stand_type", [INT(40551), INT(1), multiply(FLOAT(0.9240000247955322), INT(2)), multiply(FLOAT(1.1339998245239258), INT(2))])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_set_shadow_offset", [INT(23), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(17), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(18), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(173), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(24), FLOAT(-0.5)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(605.48486328125), FLOAT(1.8429999351501465), FLOAT(-514.474853515625), FLOAT(311.719970703125)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(24), INT(40551), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(23), INT(40551), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(17), INT(40551), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(18), INT(40551), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(173), INT(40551), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(5.300998687744141), INT(6), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(6.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("sound_play_se", [INT(40503), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("sound_stop_se", [INT(40503), FLOAT(0.2999999523162842)])
    CallFunction("camera_follow_chr", [INT(40551), FLOAT(-0.08399999141693115), FLOAT(1.6239995956420898), FLOAT(-1.251999855041504), '', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40551), FLOAT(-4.319999694824219), FLOAT(202.07196044921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.738999843597412), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(40501), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stand_type", [INT(40551), INT(0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40551), INT(0), FLOAT(-48.279998779296875), INT(0)])
    CallFunction("chr_update", [INT(40551)])
    CallFunction("chr_reset_dynamic_bone", [INT(18), INT(10), INT(1)])
    Command("Cmd_system_03", [INT(40551), INT(1), 'EV_03B_11_00_CAR_CAMERA_FIX', FLOAT(-4.319999694824219), FLOAT(202.07196044921875)])
    CallFunction("chr_look_dir", [INT(17), INT(0), INT(-20), FLOAT(0.5)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(17), '<#E_0#M_0#B_0>', 'A tempestade de areia sumiu completamente... Provavelmente', INT(10), 'só temos umas quatro horas e meia sobrando.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', 'Parece certo pra mim. Considerando o tempo pra', INT(10), 'voltar, no entanto, pode ficar bem apertado.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_follow_chr", [INT(40551), FLOAT(0.4490000009536743), FLOAT(1.4759998321533203), FLOAT(-1.4099998474121094), '', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40551), FLOAT(-7.19999885559082), FLOAT(143.6719970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.867999792098999), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_system_03", [INT(40551), INT(1), 'EV_03B_11_00_CAR_CAMERA_FIX', FLOAT(-7.19999885559082), FLOAT(143.6719970703125)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-1181.18701171875), FLOAT(126.54598999023438), FLOAT(1125.39599609375), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', 'Graças a Deus conseguimos ver pra onde estamos indo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_follow_chr", [INT(40551), FLOAT(0.06399998068809509), FLOAT(1.565999984741211), FLOAT(0.4490000009536743), '', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40551), FLOAT(-2.239999771118164), FLOAT(0.7519998550415039), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9930000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50000.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(18), INT(2)])
    CallFunction("chr_set_flag", [INT(173), INT(2)])
    CallFunction("terminate", [INT(40551), INT(1)])
    Command("Cmd_system_03", [INT(40551), INT(1), 'EV_03B_11_00_CAR_CAMERA_FIX', FLOAT(-2.239999771118164), FLOAT(0.7519998550415039)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-1181.18701171875), FLOAT(126.54598999023438), FLOAT(1125.39599609375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-1181.18701171875), FLOAT(126.54598999023438), FLOAT(1125.39599609375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-1181.18701171875), FLOAT(126.54598999023438), FLOAT(1125.39599609375), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(173), '<#L_0#G[2]#M_2#B_0><K>', 'Parece que a torre está sendo escondida por algum tipo', INT(10), 'de tecnologia de camuflagem óptica.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0><K>', 'Na nossa velocidade atual, devemos chegar em', INT(10), 'aproximadamente trinta minutos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_follow_chr", [INT(40551), FLOAT(-0.4429999589920044), FLOAT(1.5709996223449707), FLOAT(-0.39499998092651367), '', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40551), FLOAT(-8.319999694824219), FLOAT(227.23199462890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1569995880126953), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_reset_flag", [INT(18), INT(2)])
    CallFunction("chr_reset_flag", [INT(173), INT(2)])
    CallFunction("terminate", [INT(40551), INT(1)])
    Command("Cmd_system_03", [INT(40551), INT(1), 'EV_03B_11_00_CAR_CAMERA_FIX', FLOAT(-8.319999694824219), FLOAT(227.23199462890625)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', 'Esta área é conhecida por ser habitada por alguns monstros bem', INT(10), 'grandes. Imagino que teremos alguns encontros', INT(10), 'no caminho.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(40501), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26bad
    set_current_function("EV_03B_11_00_END")
    add_struct(
	id = 200,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetupRideVehicleParty', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(483.489990234375), UNDEF(0x0), FLOAT(2.2709999084472656), UNDEF(0x0), FLOAT(-405.701904296875), UNDEF(0x0), FLOAT(311.718994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.799999237060547), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

#Instructions EV_03B_11_00_END

    CallFunction("party_separate", [INT(121), INT(-1)])
    CallFunctionFromAnotherScript("system", "SetupRideVehicleParty", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(483.489990234375), FLOAT(2.2709999084472656), FLOAT(-405.701904296875), FLOAT(311.718994140625)])
    CallFunction("camera_rotate", [FLOAT(4.799999237060547), FLOAT(-45.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END_RIDE_CAR", [INT(20002)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26c55
    set_current_function("EV_03B_12_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(823), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-736.677978515625), UNDEF(0x0), FLOAT(12.174999237060547), UNDEF(0x0), FLOAT(427.0928955078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.532999038696289), UNDEF(0x0), FLOAT(-22.461997985839844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(56.571990966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis_scope', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'e39evt01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'e39evt01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'e39evt01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'veh0107', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), INT(100), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(100), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-714.0419921875), UNDEF(0x0), FLOAT(6.354999542236328), UNDEF(0x0), FLOAT(372.73193359375), UNDEF(0x0), FLOAT(337.094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-711.391845703125), UNDEF(0x0), FLOAT(6.618999481201172), UNDEF(0x0), FLOAT(370.5159912109375), UNDEF(0x0), FLOAT(337.094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-715.77880859375), UNDEF(0x0), FLOAT(6.345998764038086), UNDEF(0x0), FLOAT(370.6329345703125), UNDEF(0x0), FLOAT(337.094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-742.35888671875), UNDEF(0x0), FLOAT(9.770999908447266), UNDEF(0x0), FLOAT(451.68896484375), UNDEF(0x0), FLOAT(329.095947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40551), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-766.331787109375), UNDEF(0x0), FLOAT(19.644996643066406), UNDEF(0x0), FLOAT(491.739013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-793.04296875), UNDEF(0x0), FLOAT(21.344993591308594), UNDEF(0x0), FLOAT(626.6669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = ['EV_rock', UNDEF(0x0), 'anime', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35748), UNDEF(0x0), '<W500>Heehee... What plebians! Of course a genius like me', UNDEF(0x0), INT(10), UNDEF(0x0), 'would be able to predict their movements!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(478), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-713.535888671875), UNDEF(0x0), FLOAT(6.651998519897461), UNDEF(0x0), FLOAT(371.4229736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.372999668121338), UNDEF(0x0), FLOAT(104.49798583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-713.412841796875), UNDEF(0x0), FLOAT(6.631999969482422), UNDEF(0x0), FLOAT(371.9010009765625), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 211,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), INT(100), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(100), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<W500>Ma'am... I don't think I can handle much more...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40303), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<W500>These heat-resistant suits aren't enough... Maybe we", UNDEF(0x0), INT(10), UNDEF(0x0), 'should just contact the higher-ups already...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-714.31298828125), UNDEF(0x0), FLOAT(6.636999130249023), UNDEF(0x0), FLOAT(373.117919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.466999053955078), UNDEF(0x0), FLOAT(144.49798583984375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.224998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5889997482299805), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 211,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35749), UNDEF(0x0), '<S5>Quit your whining, you dullards!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35750), UNDEF(0x0), "<W800>Heh. Just you wait...! I'll outwit them all...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42175), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35751), UNDEF(0x0), '<W500>...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-714.1318359375), UNDEF(0x0), FLOAT(6.567998886108398), UNDEF(0x0), FLOAT(372.9959716796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4670000076293945), UNDEF(0x0), FLOAT(-13.222000122070312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.790998458862305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.426998138427734), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 211,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<W600>U-Umm...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40303), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<W600>Are you...going to answer that?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35752), UNDEF(0x0), '<S6>Of course I am!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42175), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_12_00

    CallFunction("EVENT_BEGIN", [INT(823)])
    CallFunction("camera_lookat", [FLOAT(-736.677978515625), FLOAT(12.174999237060547), FLOAT(427.0928955078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.532999038696289), FLOAT(-22.461997985839844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(56.571990966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis_scope'])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'e39evt01', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'e39evt01', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'e39evt01', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'veh0107', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_stand_type", [INT(40551), INT(1), multiply(FLOAT(0.9240000247955322), INT(2)), multiply(FLOAT(1.1339998245239258), INT(2))])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_set_shadow_offset", [INT(23), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(17), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(18), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(173), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(24), FLOAT(-0.5)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(17), INT(16)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("map_set_heat_haze", [FLOAT(0.7999999523162842), INT(100), FLOAT(-1.5), INT(100), INT(6), INT(1), INT(30), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-714.0419921875), FLOAT(6.354999542236328), FLOAT(372.73193359375), FLOAT(337.094970703125)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-711.391845703125), FLOAT(6.618999481201172), FLOAT(370.5159912109375), FLOAT(337.094970703125)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-715.77880859375), FLOAT(6.345998764038086), FLOAT(370.6329345703125), FLOAT(337.094970703125)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-742.35888671875), FLOAT(9.770999908447266), FLOAT(451.68896484375), FLOAT(329.095947265625)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(24), INT(40551), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(23), INT(40551), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(17), INT(40551), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(18), INT(40551), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(173), INT(40551), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    CallFunction("chr_curve_reset", [INT(40551)])
    CallFunction("chr_curve_add", [INT(40551), FLOAT(-766.331787109375), FLOAT(19.644996643066406), FLOAT(491.739013671875)])
    CallFunction("chr_curve_add", [INT(40551), FLOAT(-793.04296875), FLOAT(21.344993591308594), FLOAT(626.6669921875)])
    CallFunction("chr_curve_to", [INT(40551), FLOAT(12.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(8), INT(0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("sound_play_se", [INT(40504), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_rock', 'anime', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    CallFunction("chr_set_display_name", [INT(40301), 'Voz'])
    Command("Cmd_text_06", [INT(40301), '<#E_0#M_0#B_0>', INT(11), INT(35748), '<W500>Hihi... Que plebeus! Claro que uma gênia como eu', INT(10), 'conseguiria prever os movimentos deles!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("SOUND_PLAY_BGM", [INT(478), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(-713.535888671875), FLOAT(6.651998519897461), FLOAT(371.4229736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.372999668121338), FLOAT(104.49798583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-713.412841796875), FLOAT(6.631999969482422), FLOAT(371.9010009765625), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("map_set_heat_haze", [FLOAT(0.7999999523162842), INT(100), FLOAT(-1.5), INT(100), INT(2), INT(1), INT(5), FLOAT(0.0), INT(3)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("chr_set_display_name", [INT(40302), 'Voz'])
    Command("Cmd_text_06", [INT(40302), '<#E_0#M_0#B_0>', '<W500>Senhora... Acho que não aguento muito mais...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40303), 'Voz'])
    Command("Cmd_text_06", [INT(40303), '<#E_0#M_0#B_0>', '<W500>Esses trajes resistentes ao calor não são o bastante... Talvez', INT(10), 'a gente deva contatar os superiores de uma vez...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-714.31298828125), FLOAT(6.636999130249023), FLOAT(373.117919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.466999053955078), FLOAT(144.49798583984375), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.224998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5889997482299805), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(4.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("camera_vibrate", [FLOAT(0.0299999937415123), FLOAT(0.0299999937415123), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(40301), '<#E_0#M_0#B_0>', INT(11), INT(35749), '<S5>Parem de choramingar, seus lerdos!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40301), '<#E_0#M_0#B_0>', INT(11), INT(35750), '<W800>Heh. É só esperar...! Vou passar a perna em todos...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(42175), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(40301), '<#E_0#M_0#B_0>', INT(11), INT(35751), '<W500>...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-714.1318359375), FLOAT(6.567998886108398), FLOAT(372.9959716796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4670000076293945), FLOAT(-13.222000122070312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.790998458862305), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(26.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.426998138427734), INT(30), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(2.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(40302), '<#E_0#M_0#B_0>', '<W600>E-Err...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40303), '<#E_0#M_0#B_0>', '<W600>Você... vai atender isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(40301), '<#E_0#M_0#B_0>', INT(11), INT(35752), '<S6>Claro que vou!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(42175), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27e1b
    set_current_function("EV_03B_12_00_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_12_00_END

    CallFunction("SHOW_EYECATCH", [INT(0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27e54
    set_current_function("EV_03B_15_09")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(835), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-674.5849609375), UNDEF(0x0), FLOAT(8.930999755859375), UNDEF(0x0), FLOAT(390.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.639999389648438), UNDEF(0x0), FLOAT(-50.15998840332031), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.732999801635742), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3chapter02b__00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/evrid_000', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40466), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40467), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40468), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40469), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40470), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40471), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40472), UNDEF(0x0), 'chr0784', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vplane070', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40466), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40467), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40468), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40469), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40470), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40471), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40472), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), '#E[8]#e[9]#M[8]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40466), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40467), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40468), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40469), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40470), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40471), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40472), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(168), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40551), UNDEF(0x0), FLOAT(-6.670000076293945), UNDEF(0x0), FLOAT(-2.549999237060547), UNDEF(0x0), FLOAT(-9.049999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40551), UNDEF(0x0), FLOAT(6.670000076293945), UNDEF(0x0), FLOAT(-2.549999237060547), UNDEF(0x0), FLOAT(-9.049999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), FLOAT(-3.59999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(-674.501953125), UNDEF(0x0), FLOAT(7.995998382568359), UNDEF(0x0), FLOAT(390.5809326171875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(-675.1748046875), UNDEF(0x0), FLOAT(8.079998016357422), UNDEF(0x0), FLOAT(392.6300048828125), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-677.323974609375), UNDEF(0x0), FLOAT(8.17300033569336), UNDEF(0x0), FLOAT(391.2379150390625), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-677.094970703125), UNDEF(0x0), FLOAT(8.233997344970703), UNDEF(0x0), FLOAT(394.5089111328125), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-675.885986328125), UNDEF(0x0), FLOAT(8.26199722290039), UNDEF(0x0), FLOAT(399.6820068359375), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-674.099853515625), UNDEF(0x0), FLOAT(8.097999572753906), UNDEF(0x0), FLOAT(396.5379638671875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-679.906005859375), UNDEF(0x0), FLOAT(8.250999450683594), UNDEF(0x0), FLOAT(392.7479248046875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-681.962890625), UNDEF(0x0), FLOAT(8.364997863769531), UNDEF(0x0), FLOAT(396.5379638671875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-680.392822265625), UNDEF(0x0), FLOAT(8.37099838256836), UNDEF(0x0), FLOAT(398.305908203125), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-679.97802734375), UNDEF(0x0), FLOAT(8.30099868774414), UNDEF(0x0), FLOAT(395.1839599609375), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-683.885986328125), UNDEF(0x0), FLOAT(8.479000091552734), UNDEF(0x0), FLOAT(399.9539794921875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(-681.184814453125), UNDEF(0x0), FLOAT(8.489997863769531), UNDEF(0x0), FLOAT(401.0579833984375), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), FLOAT(-684.218017578125), UNDEF(0x0), FLOAT(8.406997680664062), UNDEF(0x0), FLOAT(396.5509033203125), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), FLOAT(-677.076904296875), UNDEF(0x0), FLOAT(8.279998779296875), UNDEF(0x0), FLOAT(396.8380126953125), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), FLOAT(-683.5849609375), UNDEF(0x0), FLOAT(8.32699966430664), UNDEF(0x0), FLOAT(393.1708984375), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), FLOAT(-680.31884765625), UNDEF(0x0), FLOAT(8.205997467041016), UNDEF(0x0), FLOAT(390.10791015625), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40466), UNDEF(0x0), FLOAT(-687.261962890625), UNDEF(0x0), FLOAT(8.474998474121094), UNDEF(0x0), FLOAT(397.742919921875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40467), UNDEF(0x0), FLOAT(-686.25390625), UNDEF(0x0), FLOAT(8.515998840332031), UNDEF(0x0), FLOAT(400.14794921875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40468), UNDEF(0x0), FLOAT(-679.85693359375), UNDEF(0x0), FLOAT(8.572998046875), UNDEF(0x0), FLOAT(403.64990234375), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40469), UNDEF(0x0), FLOAT(-678.56884765625), UNDEF(0x0), FLOAT(8.427997589111328), UNDEF(0x0), FLOAT(400.2969970703125), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40470), UNDEF(0x0), FLOAT(-677.60595703125), UNDEF(0x0), FLOAT(8.13399887084961), UNDEF(0x0), FLOAT(389.044921875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40471), UNDEF(0x0), FLOAT(-672.85986328125), UNDEF(0x0), FLOAT(7.959999084472656), UNDEF(0x0), FLOAT(393.450927734375), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40472), UNDEF(0x0), FLOAT(-683.872802734375), UNDEF(0x0), FLOAT(8.606998443603516), UNDEF(0x0), FLOAT(403.197998046875), UNDEF(0x0), FLOAT(139.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-764.35400390625), UNDEF(0x0), FLOAT(141.6719970703125), UNDEF(0x0), FLOAT(310.281982421875), UNDEF(0x0), FLOAT(148.68499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(0.052999988198280334), UNDEF(0x0), FLOAT(1.0859999656677246), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.239997863769531), UNDEF(0x0), FLOAT(-55.67999267578125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.12099838256836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40466), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40467), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40468), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40469), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40470), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40471), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40472), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(168), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40458), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40459), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40460), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40461), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40462), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40463), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40464), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40465), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40466), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40467), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40468), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40469), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40470), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40471), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40472), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40462), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40463), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40464), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40465), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40466), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40467), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40468), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40469), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40470), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40471), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40472), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.719999313354492), UNDEF(0x0), FLOAT(-50.47999572753906), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.952999114990234), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42122), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42174), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(478), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(-0.020999997854232788), UNDEF(0x0), FLOAT(1.4239997863769531), UNDEF(0x0), FLOAT(0.26399993896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(-24.519996643066406), UNDEF(0x0), FLOAT(46.532989501953125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2589998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.13799995183944702), UNDEF(0x0), FLOAT(1.4619998931884766), UNDEF(0x0), FLOAT(0.45799994468688965), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(-28.279998779296875), UNDEF(0x0), FLOAT(41.45298767089844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6079998016357422), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(80.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41472), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 214,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), INT(40551), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(168), UNDEF(0x0), FLOAT(0.03700000047683716), UNDEF(0x0), FLOAT(1.4229998588562012), UNDEF(0x0), FLOAT(0.13199996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.654998779296875), UNDEF(0x0), FLOAT(-52.58000183105469), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.016999997198581696), UNDEF(0x0), FLOAT(1.4099998474121094), UNDEF(0x0), FLOAT(0.1809999942779541), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.334999084472656), UNDEF(0x0), FLOAT(-43.25999450683594), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7969999313354492), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 213,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 198,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(168), UNDEF(0x0), '<#L[7]#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36002), UNDEF(0x0), "<S5>Y-You could've at least given us a ride!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42122), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42174), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_15_09

    CallFunction("EVENT_BEGIN", [INT(835)])
    CallFunction("camera_lookat", [FLOAT(-674.5849609375), FLOAT(8.930999755859375), FLOAT(390.531982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.639999389648438), FLOAT(-50.15998840332031), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.732999801635742), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3chapter02b__00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/evrid_000', INT(0)])
    CallFunction("chr_create", [INT(168), '', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40457), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40458), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40459), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40460), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40461), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40462), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40463), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40464), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40465), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40466), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40467), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40468), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40469), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40470), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40471), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40472), 'chr0784', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vplane070', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(168), INT(0), INT(0)])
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
    CallFunction("event_entry_chr", [INT(40466), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40467), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40468), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40469), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40470), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40471), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40472), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_face", [INT(168), '#E[8]#e[9]#M[8]#B_0'])
    CallFunction("chr_face", [INT(40451), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40452), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40453), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40454), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40455), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40456), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40457), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40458), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40459), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40460), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40461), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40462), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40463), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40464), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40465), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40466), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40467), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40468), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40469), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40470), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40471), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(40472), '#E_8#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(40551), or1(INT(16), INT(8))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(-2), INT(168), INT(0), FLOAT(1.0), INT(2), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(-2), INT(40551), FLOAT(-6.670000076293945), FLOAT(-2.549999237060547), FLOAT(-9.049999237060547), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(-2), INT(40551), FLOAT(6.670000076293945), FLOAT(-2.549999237060547), FLOAT(-9.049999237060547), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(-2), INT(40551), FLOAT(0.0), FLOAT(-1.5), FLOAT(-3.59999942779541), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_set_pos", [INT(168), FLOAT(-674.501953125), FLOAT(7.995998382568359), FLOAT(390.5809326171875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(-675.1748046875), FLOAT(8.079998016357422), FLOAT(392.6300048828125), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-677.323974609375), FLOAT(8.17300033569336), FLOAT(391.2379150390625), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-677.094970703125), FLOAT(8.233997344970703), FLOAT(394.5089111328125), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-675.885986328125), FLOAT(8.26199722290039), FLOAT(399.6820068359375), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-674.099853515625), FLOAT(8.097999572753906), FLOAT(396.5379638671875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-679.906005859375), FLOAT(8.250999450683594), FLOAT(392.7479248046875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-681.962890625), FLOAT(8.364997863769531), FLOAT(396.5379638671875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-680.392822265625), FLOAT(8.37099838256836), FLOAT(398.305908203125), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-679.97802734375), FLOAT(8.30099868774414), FLOAT(395.1839599609375), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-683.885986328125), FLOAT(8.479000091552734), FLOAT(399.9539794921875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40461), FLOAT(-681.184814453125), FLOAT(8.489997863769531), FLOAT(401.0579833984375), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40462), FLOAT(-684.218017578125), FLOAT(8.406997680664062), FLOAT(396.5509033203125), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40463), FLOAT(-677.076904296875), FLOAT(8.279998779296875), FLOAT(396.8380126953125), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40464), FLOAT(-683.5849609375), FLOAT(8.32699966430664), FLOAT(393.1708984375), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40465), FLOAT(-680.31884765625), FLOAT(8.205997467041016), FLOAT(390.10791015625), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40466), FLOAT(-687.261962890625), FLOAT(8.474998474121094), FLOAT(397.742919921875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40467), FLOAT(-686.25390625), FLOAT(8.515998840332031), FLOAT(400.14794921875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40468), FLOAT(-679.85693359375), FLOAT(8.572998046875), FLOAT(403.64990234375), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40469), FLOAT(-678.56884765625), FLOAT(8.427997589111328), FLOAT(400.2969970703125), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40470), FLOAT(-677.60595703125), FLOAT(8.13399887084961), FLOAT(389.044921875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40471), FLOAT(-672.85986328125), FLOAT(7.959999084472656), FLOAT(393.450927734375), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40472), FLOAT(-683.872802734375), FLOAT(8.606998443603516), FLOAT(403.197998046875), FLOAT(139.7869873046875)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-764.35400390625), FLOAT(141.6719970703125), FLOAT(310.281982421875), FLOAT(148.68499755859375)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_follow_chr", [INT(168), FLOAT(0.052999988198280334), FLOAT(1.0859999656677246), FLOAT(-0.04999999701976776), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.239997863769531), FLOAT(-55.67999267578125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.12099838256836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_move_forward", [INT(168), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40451), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40452), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40453), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40454), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40455), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40456), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40457), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40458), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40459), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40460), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40461), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40462), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40463), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40464), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40465), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40466), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40467), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40468), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40469), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40470), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40471), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40472), FLOAT(1000.0), FLOAT(2.0), INT(0), INT(67108864)])
    Command("SetAnimation", [INT(168), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40457), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40458), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40459), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40460), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40461), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40462), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40463), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40464), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40465), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40466), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40467), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40468), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40469), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40470), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40471), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40472), INT(2), 'AniEvRun', INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(168), FLOAT(0.19999998807907104), INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_81"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40451), LoadResult(0)])

    Label("Loc_81")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_82"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40452), LoadResult(0)])

    Label("Loc_82")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_83"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40453), LoadResult(0)])

    Label("Loc_83")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_84"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40454), LoadResult(0)])

    Label("Loc_84")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_85"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40455), LoadResult(0)])

    Label("Loc_85")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_86"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40456), LoadResult(0)])

    Label("Loc_86")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_87"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40457), LoadResult(0)])

    Label("Loc_87")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_88"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40458), LoadResult(0)])

    Label("Loc_88")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_89"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40459), LoadResult(0)])

    Label("Loc_89")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_90"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40460), LoadResult(0)])

    Label("Loc_90")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_91"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40461), LoadResult(0)])

    Label("Loc_91")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_92"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40462), LoadResult(0)])

    Label("Loc_92")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_93"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40463), LoadResult(0)])

    Label("Loc_93")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_94"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40464), LoadResult(0)])

    Label("Loc_94")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_95"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40465), LoadResult(0)])

    Label("Loc_95")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_96"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40466), LoadResult(0)])

    Label("Loc_96")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_97"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40467), LoadResult(0)])

    Label("Loc_97")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_98"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40468), LoadResult(0)])

    Label("Loc_98")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_99"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40469), LoadResult(0)])

    Label("Loc_99")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_100"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40470), LoadResult(0)])

    Label("Loc_100")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_101"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40471), LoadResult(0)])

    Label("Loc_101")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_102"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40472), LoadResult(0)])

    Label("Loc_102")

    CallFunction("camera_rotate", [FLOAT(5.719999313354492), FLOAT(-50.47999572753906), FLOAT(1.0), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.952999114990234), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), FLOAT(3.5), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("sound_play_se", [INT(42012), FLOAT(-4.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42122), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42174), FLOAT(-4.0), INT(1), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42001), FLOAT(-5.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(478), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_follow_chr", [INT(168), FLOAT(-0.020999997854232788), FLOAT(1.4239997863769531), FLOAT(0.26399993896484375), '', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(168), FLOAT(-24.519996643066406), FLOAT(46.532989501953125), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2589998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(-0.13799995183944702), FLOAT(1.4619998931884766), FLOAT(0.45799994468688965), FLOAT(3.0), INT(2), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(168), FLOAT(-28.279998779296875), FLOAT(41.45298767089844), FLOAT(1.0), FLOAT(3.0), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6079998016357422), FLOAT(3.0), INT(2), INT(-1)])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(80.0), INT(0), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41472), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_dof_set_focus_chr", [INT(40551), '', INT(0), INT(0), INT(0), INT(1), FLOAT(1.0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(168), INT(40551), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_follow_chr", [INT(168), FLOAT(0.03700000047683716), FLOAT(1.4229998588562012), FLOAT(0.13199996948242188), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.654998779296875), FLOAT(-52.58000183105469), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(0.016999997198581696), FLOAT(1.4099998474121094), FLOAT(0.1809999942779541), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.334999084472656), FLOAT(-43.25999450683594), FLOAT(3.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7969999313354492), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(168), '<#L[7]#G[4]#M_6#B_0#S_1>', INT(11), INT(36002), '<S5>V-Você poderia pelo menos ter nos dado uma carona!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("sound_stop_se", [INT(42012), INT(1)])
    CallFunction("sound_stop_se", [INT(42122), INT(1)])
    CallFunction("sound_stop_se", [INT(42174), INT(1)])
    CallFunction("sound_stop_se", [INT(42001), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a3f8
    set_current_function("EV_03B_15_09_END")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_4031b', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.ChapterEnd', UNDEF(0x0)],
    )

#Instructions EV_03B_15_09_END

    CallFunction("UI_ROUTE_END", [INT(0), 'vis3_4031b', FLOAT(1.0)])
    CallFunctionFromAnotherScript("system", "ChapterEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a431
    set_current_function("QSK201_06_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7266), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.385986328125), UNDEF(0x0), FLOAT(6.035999298095703), UNDEF(0x0), FLOAT(-441.39599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-630.041015625), UNDEF(0x0), FLOAT(4.358999252319336), UNDEF(0x0), FLOAT(-443.12890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-625.15185546875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-437.5469970703125), UNDEF(0x0), FLOAT(240.8289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-624.212890625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-436.06494140625), UNDEF(0x0), FLOAT(240.8289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-626.93994140625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-436.574951171875), UNDEF(0x0), FLOAT(240.8289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-626.50390625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-434.4969482421875), UNDEF(0x0), FLOAT(240.8289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-624.73291015625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-434.2178955078125), UNDEF(0x0), FLOAT(240.8289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), FLOAT(-639.658935546875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-443.1939697265625), UNDEF(0x0), FLOAT(150.1739501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), FLOAT(-640.5419921875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-443.66796875), UNDEF(0x0), FLOAT(129.31097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-639.9658203125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-445.4249267578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-641.575927734375), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-443.6099853515625), UNDEF(0x0), FLOAT(87.93798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-638.018798828125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.29296875), UNDEF(0x0), FLOAT(288.9969482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-640.810791015625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-442.4580078125), UNDEF(0x0), FLOAT(130.68896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-638.725830078125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-445.158935546875), UNDEF(0x0), FLOAT(337.1949462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-639.143798828125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-442.1109619140625), UNDEF(0x0), FLOAT(169.24298095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-641.005859375), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-445.06298828125), UNDEF(0x0), FLOAT(39.08799743652344), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.5478515625), UNDEF(0x0), FLOAT(4.071998596191406), UNDEF(0x0), FLOAT(-443.4449462890625), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.388916015625), UNDEF(0x0), FLOAT(4.812999725341797), UNDEF(0x0), FLOAT(-444.9149169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.43799591064453), UNDEF(0x0), FLOAT(171.28900146484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0229997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'Heh. Was planning on using the bum as bait for', UNDEF(0x0), INT(10), UNDEF(0x0), 'reeling us in a whole boatload of merchandise, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_8#M_4#B_0>', UNDEF(0x0), "Who knew we'd hook a big one so fast?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "She's in good condition, too. Bet she'll fetch us a", UNDEF(0x0), INT(10), UNDEF(0x0), 'pretty mira.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-640.162841796875), UNDEF(0x0), FLOAT(4.052999496459961), UNDEF(0x0), FLOAT(-443.56298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.841995239257812), UNDEF(0x0), FLOAT(-52.230987548828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3829994201660156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(62994), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Grr... Who the hell are you guys?! Why did you take', UNDEF(0x0), INT(10), UNDEF(0x0), 'Nasri...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'And where are you taking us?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8153), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Sorry you got dragged into this, little lady...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'What are you apologizing for?! These guys are the', UNDEF(0x0), INT(10), UNDEF(0x0), 'ones who—', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-640.453857421875), UNDEF(0x0), FLOAT(5.1269989013671875), UNDEF(0x0), FLOAT(-445.3519287109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.601999282836914), UNDEF(0x0), FLOAT(139.968994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7279996871948242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(62994), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(62994), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-639.0078125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.77392578125), UNDEF(0x0), FLOAT(308.989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(8153), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaruki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(10514), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62996), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Cheeky one, aint'cha...? Got a feeling you don't quite", UNDEF(0x0), INT(10), UNDEF(0x0), "understand the position you're in, kid.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(62996), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Knock it off. If we want to sell her at a high price, she', UNDEF(0x0), INT(10), UNDEF(0x0), "can't have a scratch on her.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.72998046875), UNDEF(0x0), FLOAT(4.4029998779296875), UNDEF(0x0), FLOAT(-444.2958984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4779999256134033), UNDEF(0x0), FLOAT(139.52899169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8789997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "But you, Nasri... You're a different story.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "After all, your job's over now. We don't need a", UNDEF(0x0), INT(10), UNDEF(0x0), 'honeypot anymore.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E_K#M_4#B_0>', UNDEF(0x0), 'Heh. So, maybe I should just put you in your place,', UNDEF(0x0), INT(10), UNDEF(0x0), 'yeah? If I hit you hard enough, you might even lose', UNDEF(0x0), INT(10), UNDEF(0x0), 'the will to fight altogether.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8153), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), "I-If that means Sinem won't get hurt, then...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'Why are you doing this...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.264892578125), UNDEF(0x0), FLOAT(5.193998336791992), UNDEF(0x0), FLOAT(-444.7899169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.599998474121094), UNDEF(0x0), FLOAT(-148.4959716796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.113999843597412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-638.221923828125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.27294921875), UNDEF(0x0), FLOAT(303.89697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYarukiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "You know why. We're gonna use you guys as a", UNDEF(0x0), INT(10), UNDEF(0x0), 'stepping stone to making the kinda money we', UNDEF(0x0), INT(10), UNDEF(0x0), 'enjoyed in our prime!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), 'Our previous boss lost his head over some woman,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you see. Ended up tanking all our profits because', UNDEF(0x0), INT(10), UNDEF(0x0), 'of her...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), 'Then, just when we thought she had dumped the guy', UNDEF(0x0), INT(10), UNDEF(0x0), 'for good, we ended up in a clash against Almata of all', UNDEF(0x0), INT(10), UNDEF(0x0), 'people...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Gah! If it wasn't for that dumb broad pickin' a fight", UNDEF(0x0), INT(10), UNDEF(0x0), "with 'em...!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-640.160888671875), UNDEF(0x0), FLOAT(4.580999374389648), UNDEF(0x0), FLOAT(-444.18798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.84000015258789), UNDEF(0x0), FLOAT(-155.7359619140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.428999900817871), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), 'Suspicious Man', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62996), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "But after all these years of hardship, our luck's finally", UNDEF(0x0), INT(10), UNDEF(0x0), 'changed for the better...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62996), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "After all, now that Almata's no longer in the picture,", UNDEF(0x0), INT(10), UNDEF(0x0), 'we can do whatever the hell we want!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0><KR>', UNDEF(0x0), 'Thanks for incriminating yourselves!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'So the culprits really were stragglers from the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Nocturnium...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), '#E[E]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), '#E[E]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-629.426025390625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.9329833984375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-629.224853515625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-438.8629150390625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-630.614013671875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-438.6259765625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-631.40087890625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-437.23095703125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-630.32080078125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-437.3369140625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-629.781005859375), UNDEF(0x0), FLOAT(3.040999412536621), UNDEF(0x0), FLOAT(-439.7469482421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-641.47998046875), UNDEF(0x0), FLOAT(4.106998443603516), UNDEF(0x0), FLOAT(-444.9158935546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-630.3359375), UNDEF(0x0), FLOAT(4.343999862670898), UNDEF(0x0), FLOAT(-438.6279296875), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 219,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E[E]#M_2#B_0><K>', UNDEF(0x0), 'Wh-Who the hell...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-640.643798828125), UNDEF(0x0), FLOAT(4.590000152587891), UNDEF(0x0), FLOAT(-444.304931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.954998016357422), UNDEF(0x0), FLOAT(-128.96795654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7119998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-631.40087890625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-437.23095703125), UNDEF(0x0), FLOAT(231.31695556640625), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0><KR>', UNDEF(0x0), "You're Sinem, right? Fazil gave us a request to", UNDEF(0x0), INT(10), UNDEF(0x0), 'find you!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#L_7#G[2]#M_2#B_0>', UNDEF(0x0), 'Fazil...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), 'Nocturnium Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62996), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Request...? What are you talking about?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-631.35302734375), UNDEF(0x0), FLOAT(5.295000076293945), UNDEF(0x0), FLOAT(-437.2879638671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.152000427246094), UNDEF(0x0), FLOAT(71.07098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8519999980926514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-637.91796875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.513916015625), UNDEF(0x0), FLOAT(68.53298950195312), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-639.577880859375), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-445.927978515625), UNDEF(0x0), FLOAT(66.81698608398438), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-639.517822265625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.75390625), UNDEF(0x0), FLOAT(70.37298583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-641.0869140625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-442.1019287109375), UNDEF(0x0), FLOAT(82.31900024414062), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-639.2919921875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-441.909912109375), UNDEF(0x0), FLOAT(83.031982421875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Heh. Brevity is a bit difficult when stating our', UNDEF(0x0), INT(10), UNDEF(0x0), 'position here.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Let's just say we're currently undertaking 4SPGs in", UNDEF(0x0), INT(10), UNDEF(0x0), "Arkride Solutions' stead.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.9599609375), UNDEF(0x0), FLOAT(4.315999984741211), UNDEF(0x0), FLOAT(-443.39599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.407997131347656), UNDEF(0x0), FLOAT(-89.80899047851562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.488999843597412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E_E#M_A#B_0>', UNDEF(0x0), "Arkride Solutions...! So that's how Fazil...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8153), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "I-If I'm rememberin' right, they're the ones who gave", UNDEF(0x0), INT(10), UNDEF(0x0), 'you the chance to turn over a new leaf, little lady...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-639.5859375), UNDEF(0x0), FLOAT(5.101999282836914), UNDEF(0x0), FLOAT(-445.116943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.391998291015625), UNDEF(0x0), FLOAT(-143.72900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5879998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), 'Nocturnium Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Arkride Solutions...! Those guys who destroyed', UNDEF(0x0), INT(10), UNDEF(0x0), 'Almata...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Nocturnium Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Hmph. But you're just their stand-ins, right? I ain't", UNDEF(0x0), INT(10), UNDEF(0x0), 'scared of you!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_6#M_A#B_0>', UNDEF(0x0), "In fact, this could work in our favor! We'll capture all", UNDEF(0x0), INT(10), UNDEF(0x0), 'of you and sell you off at a premium!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-641.18701171875), UNDEF(0x0), FLOAT(5.115999221801758), UNDEF(0x0), FLOAT(-444.5189208984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.271999359130859), UNDEF(0x0), FLOAT(-47.48899841308594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7069997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), 'Nocturnium Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62996), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Consider it an honor! Your sacrifice will go toward', UNDEF(0x0), INT(10), UNDEF(0x0), 'bringing the Nocturnium back to its former glory!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-630.369873046875), UNDEF(0x0), FLOAT(5.095998764038086), UNDEF(0x0), FLOAT(-438.199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.924999237060547), UNDEF(0x0), FLOAT(40.07099914550781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5119996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'I refuse to allow you to treat people like objects any', UNDEF(0x0), INT(10), UNDEF(0x0), 'longer!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "And you better believe the church ain't overlookin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'this, either.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'For the sake of this request, and as a member of the', UNDEF(0x0), INT(10), UNDEF(0x0), "clergy, I'm gonna do everything in my power to make", UNDEF(0x0), INT(10), UNDEF(0x0), 'sure these plans of yours have no future!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK201_06_00

    CallFunction("EVENT_BEGIN", [INT(7266)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-639.385986328125), FLOAT(6.035999298095703), FLOAT(-441.39599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-630.041015625), FLOAT(4.358999252319336), FLOAT(-443.12890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(8021), '', '', INT(0)])
    CallFunction("chr_create", [INT(8153), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8021), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8153), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62995), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62996), INT(0), INT(0)])
    CallFunction("chr_face", [INT(62990), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(62991), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(62992), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(62993), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(62994), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(62995), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(62996), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("CHR_SETARM", [INT(17), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(18), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(23), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(24), INT(0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-625.15185546875), FLOAT(3.7170000076293945), FLOAT(-437.5469970703125), FLOAT(240.8289794921875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-624.212890625), FLOAT(3.7170000076293945), FLOAT(-436.06494140625), FLOAT(240.8289794921875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-626.93994140625), FLOAT(3.7170000076293945), FLOAT(-436.574951171875), FLOAT(240.8289794921875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-626.50390625), FLOAT(3.7170000076293945), FLOAT(-434.4969482421875), FLOAT(240.8289794921875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-624.73291015625), FLOAT(3.7170000076293945), FLOAT(-434.2178955078125), FLOAT(240.8289794921875)])
    CallFunction("chr_set_pos", [INT(8021), FLOAT(-639.658935546875), FLOAT(3.7170000076293945), FLOAT(-443.1939697265625), FLOAT(150.1739501953125)])
    CallFunction("chr_set_pos", [INT(8153), FLOAT(-640.5419921875), FLOAT(3.7170000076293945), FLOAT(-443.66796875), FLOAT(129.31097412109375)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-639.9658203125), FLOAT(3.7170000076293945), FLOAT(-445.4249267578125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-641.575927734375), FLOAT(3.7170000076293945), FLOAT(-443.6099853515625), FLOAT(87.93798828125)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-638.018798828125), FLOAT(3.7170000076293945), FLOAT(-444.29296875), FLOAT(288.9969482421875)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-640.810791015625), FLOAT(3.7170000076293945), FLOAT(-442.4580078125), FLOAT(130.68896484375)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-638.725830078125), FLOAT(3.7170000076293945), FLOAT(-445.158935546875), FLOAT(337.1949462890625)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-639.143798828125), FLOAT(3.7170000076293945), FLOAT(-442.1109619140625), FLOAT(169.24298095703125)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-641.005859375), FLOAT(3.7170000076293945), FLOAT(-445.06298828125), FLOAT(39.08799743652344)])
    Command("SetAnimation", [INT(8021), INT(2), 'AniEv02005'])
    Command("SetAnimation", [INT(8153), INT(2), 'AniEv02005'])
    CallFunction("chr_face", [INT(8021), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8153), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62990), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(62991), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(62992), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(62993), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(62994), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(62995), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(62996), INT(8021), INT(0)])
    CallFunction("chr_look_chr", [INT(8021), INT(62994), INT(0)])
    CallFunction("chr_look_chr", [INT(8153), INT(62994), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(62990), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(62990), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(62990), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(62990), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(62990), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-639.5478515625), FLOAT(4.071998596191406), FLOAT(-443.4449462890625), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-4.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("SOUND_PLAY_BGM", [INT(121), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-639.388916015625), FLOAT(4.812999725341797), FLOAT(-444.9149169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.43799591064453), FLOAT(171.28900146484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0229997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvUdegumi'])
    CallFunction("chr_set_display_name", [INT(62990), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62990), '<#E[1]#M_A#B_0>', 'Heh. Planejava usar o vagabundo como isca pra', INT(10), 'pescar um barco cheio de mercadoria, mas...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62990), '<#E_8#M_4#B_0>', 'Quem diria que a gente pegaria um peixão tão rápido?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvTekosi'])
    CallFunction("chr_set_display_name", [INT(62994), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62994), '<#E_2#M_4#B_0>', 'Ela tá em boa condição também. Aposto que vai render', INT(10), 'uma boa grana.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-640.162841796875), FLOAT(4.052999496459961), FLOAT(-443.56298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.841995239257812), FLOAT(-52.230987548828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.3829994201660156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8021), INT(62994), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8021), '<#E_2#M_2#B_0>', 'Grr... Quem diabos são vocês?! Por que levaram', INT(10), 'o Nasri...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8021), '<#E_6#M_2#B_0>', 'E pra onde estão levando a gente?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8153), INT(8021), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8153), '<#E_8#M_2#B_0>', 'Sinto muito que você tenha sido arrastada pra isso, mocinha...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8021), INT(8153), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(8021), '<#E_6#M_2#B_0>', 'Pelo que você tá pedindo desculpas?! Esses caras são', INT(10), 'quem—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-640.453857421875), FLOAT(5.1269989013671875), FLOAT(-445.3519287109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.601999282836914), FLOAT(139.968994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7279996871948242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8153), INT(62994), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(8021), INT(62994), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-639.0078125), FLOAT(3.7170000076293945), FLOAT(-444.77392578125), FLOAT(308.989990234375)])
    CallFunction("chr_look_chr", [INT(62994), INT(8153), INT(0)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvYaruki'])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', FLOAT(0.5), INT(10514), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(62996), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62996), '<#E_2#M_2#B_0>', 'Atrevida, né...? Tenho a sensação de que você não', INT(10), 'entende bem a posição em que está, garota.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(62990), INT(62996), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_display_name", [INT(62990), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62990), '<#E_0#M_A#B_0>', 'Corta essa. Se quisermos vendê-la por um preço alto, ela', INT(10), 'não pode ter um arranhão sequer.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62990), ''])
    CallFunction("camera_lookat", [FLOAT(-639.72998046875), FLOAT(4.4029998779296875), FLOAT(-444.2958984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.4779999256134033), FLOAT(139.52899169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8789997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvSquat'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_display_name", [INT(62994), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62994), '<#E[3]#M_2#B_0>', 'Mas você, Nasri... Você é outra história.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62994), '<#E_8#M_A#B_0>', 'Afinal, seu trabalho acabou agora. Não precisamos mais', INT(10), 'de uma isca.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62994), '<#E_K#M_4#B_0>', 'Heh. Então, talvez eu deva te colocar no seu lugar,', INT(10), 'né? Se eu bater forte o bastante, você pode até perder', INT(10), 'a vontade de lutar de vez.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(62990), INT(8153), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8153), '<#E_8#M_2#B_0><K>', 'S-Se isso significa que a Sinem não vai se machucar, então...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8021), '<#E_6#M_2#B_0><KR>', 'Por que estão fazendo isso...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-639.264892578125), FLOAT(5.193998336791992), FLOAT(-444.7899169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.599998474121094), FLOAT(-148.4959716796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.113999843597412), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(62990), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62991), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62992), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62993), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62994), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62995), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62996), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-638.221923828125), FLOAT(3.7170000076293945), FLOAT(-444.27294921875), FLOAT(303.89697265625)])
    CallFunction("chr_look_chr", [INT(62990), INT(8021), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_look_chr", [INT(62994), INT(8021), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvYarukiEnd'])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvSquatEnd'])
    CallFunction("chr_set_display_name", [INT(62990), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62990), '<#E_6#M_2#B_0>', 'Cês sabem por quê. Vamos usar vocês como', INT(10), 'trampolim pra ganhar o tipo de grana que a gente', INT(10), 'curtia no nosso auge!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62990), '<#E[7]#M_2#B_0>', 'Nosso chefe anterior perdeu a cabeça por uma', INT(10), 'mulher, sabe? Acabou afundando todos os nossos', INT(10), 'lucros por causa dela...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(62994), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(62994), INT(-20), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_display_name", [INT(62994), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62994), '<#E[7]#M_2#B_0>', 'Aí, logo quando a gente achou que ela tinha largado', INT(10), 'o cara de vez, acabamos batendo de frente justo', INT(10), 'com a Almata...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62994), '<#E_6#M_2#B_0>', 'Gah! Se não fosse aquela vadia burra comprando', INT(10), 'briga com eles...!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-640.160888671875), FLOAT(4.580999374389648), FLOAT(-444.18798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.84000015258789), FLOAT(-155.7359619140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.428999900817871), INT(10), INT(2), INT(-1)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvUdegumi'])
    CallFunction("chr_set_display_name", [INT(62996), 'Homem Suspeito'])
    Command("Cmd_text_06", [INT(62996), '<#E[3]#M_2#B_0>', 'Mas depois de todos esses anos de perrengue,', INT(10), 'nossa sorte finalmente mudou pra melhor...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62996), '<#E_2#M_4#B_0>', 'Afinal, agora que a Almata saiu de cena,', INT(10), 'podemos fazer o que diabos a gente quiser!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62992), ''])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0><KR>', 'Obrigado por se incriminarem!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0><KR>', 'Então os culpados eram mesmo remanescentes', INT(10), 'da Nocturnium...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(62990), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62990), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62990), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(62991), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62991), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62991), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(62992), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62992), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62992), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(62993), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62993), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62993), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(62994), '#E_6#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(62994), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62994), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62994), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(62995), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62995), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(62995), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(62996), '#E_6#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(62996), INT(23), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("EMO_BIKKURI", [INT(62996), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(8021), '#E[E]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(8021), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(8021), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(8153), '#E[E]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(8153), INT(23), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(8153), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_move_to", [INT(17), FLOAT(-629.426025390625), FLOAT(3.7170000076293945), FLOAT(-439.9329833984375), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(18), FLOAT(-629.224853515625), FLOAT(3.7170000076293945), FLOAT(-438.8629150390625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-630.614013671875), FLOAT(3.7170000076293945), FLOAT(-438.6259765625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-631.40087890625), FLOAT(3.7170000076293945), FLOAT(-437.23095703125), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-630.32080078125), FLOAT(3.7170000076293945), FLOAT(-437.3369140625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(17), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(18), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(23), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(24), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(173), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_103"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_103")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_104"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_104")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_105"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(23), LoadResult(0)])

    Label("Loc_105")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_106"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(24), LoadResult(0)])

    Label("Loc_106")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_107"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_107")

    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-629.781005859375), FLOAT(3.040999412536621), FLOAT(-439.7469482421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-641.47998046875), FLOAT(4.106998443603516), FLOAT(-444.9158935546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-630.3359375), FLOAT(4.343999862670898), FLOAT(-438.6279296875), INT(2), INT(2), INT(-1)])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_turn_to_chr", [INT(62990), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62991), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62992), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62993), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62994), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62995), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62996), INT(23), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_wait_move", [INT(17)])
    CallFunction("chr_wait_move", [INT(18)])
    CallFunction("chr_wait_move", [INT(23)])
    CallFunction("chr_wait_move", [INT(24)])
    CallFunction("chr_wait_move", [INT(173)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(8021), '<#E[E]#M_2#B_0><K>', 'Q-Quem diabos...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-640.643798828125), FLOAT(4.590000152587891), FLOAT(-444.304931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.954998016357422), FLOAT(-128.96795654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7119998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-631.40087890625), FLOAT(3.7170000076293945), FLOAT(-437.23095703125), FLOAT(231.31695556640625)])
    CallFunction("chr_look_chr", [INT(18), INT(8021), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0><KR>', 'Você é a Sinem, né? O Fazil nos fez um pedido', INT(10), 'pra te encontrar!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8021), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8153), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62990), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62991), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62992), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62993), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62994), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62995), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62996), INT(18), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8021), '<#L_7#G[2]#M_2#B_0>', 'Fazil...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62996), 'Membro da Nocturnium'])
    Command("Cmd_text_06", [INT(62996), '<#E_6#M_2#B_0>', 'Pedido...? Do que vocês estão falando?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-631.35302734375), FLOAT(5.295000076293945), FLOAT(-437.2879638671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.152000427246094), FLOAT(71.07098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8519999980926514), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-637.91796875), FLOAT(3.7170000076293945), FLOAT(-444.513916015625), FLOAT(68.53298950195312)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-639.577880859375), FLOAT(3.7170000076293945), FLOAT(-445.927978515625), FLOAT(66.81698608398438)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-639.517822265625), FLOAT(3.7170000076293945), FLOAT(-444.75390625), FLOAT(70.37298583984375)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-641.0869140625), FLOAT(3.7170000076293945), FLOAT(-442.1019287109375), FLOAT(82.31900024414062)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-639.2919921875), FLOAT(3.7170000076293945), FLOAT(-441.909912109375), FLOAT(83.031982421875)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', 'Heh. Ser breve é um pouco difícil quando se trata', INT(10), 'da nossa posição aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', 'Digamos apenas que estamos cuidando das 4SPGs', INT(10), 'no lugar da Soluções Arkride.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-639.9599609375), FLOAT(4.315999984741211), FLOAT(-443.39599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.407997131347656), FLOAT(-89.80899047851562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.488999843597412), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8021), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8153), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62990), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62991), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62992), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62993), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62994), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62995), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62996), INT(24), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(62990), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(62991), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(62992), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(62993), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(62994), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(62995), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(62996), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(8021), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(8153), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(8021), '<#E_E#M_A#B_0>', 'Soluções Arkride...! Então foi assim que o Fazil...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8153), INT(8021), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8153), '<#E_E#M_2#B_0>', 'S-Se eu tô lembrando bem, foram eles que te deram', INT(10), 'a chance de virar a página, mocinha...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-639.5859375), FLOAT(5.101999282836914), FLOAT(-445.116943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.391998291015625), FLOAT(-143.72900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5879998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_display_name", [INT(62994), 'Membro da Nocturnium'])
    Command("Cmd_text_06", [INT(62994), '<#E_6#M_2#B_0>', 'Soluções Arkride...! Aqueles caras que destruíram', INT(10), 'a Almata...?!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvArmed'])
    CallFunction("chr_set_display_name", [INT(62990), 'Membro da Nocturnium'])
    Command("Cmd_text_06", [INT(62990), '<#E[3]#M_2#B_0>', 'Hmph. Mas vocês são só os substitutos, né? Eu não', INT(10), 'tenho medo de vocês!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62990), '<#E_6#M_A#B_0>', 'Na verdade, isso pode funcionar a nosso favor! Vamos', INT(10), 'capturar todos vocês e vendê-los por uma nota preta!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-641.18701171875), FLOAT(5.115999221801758), FLOAT(-444.5189208984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.271999359130859), FLOAT(-47.48899841308594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7069997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvArmed'])
    CallFunction("chr_set_display_name", [INT(62996), 'Membro da Nocturnium'])
    Command("Cmd_text_06", [INT(62996), '<#E_6#M_2#B_0>', 'Considerem uma honra! O sacrifício de vocês servirá', INT(10), 'pra trazer a Nocturnium de volta à sua antiga glória!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-630.369873046875), FLOAT(5.095998764038086), FLOAT(-438.199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.924999237060547), FLOAT(40.07099914550781), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5119996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(173), '<#E_6#M_2#B_0>', 'Eu me recuso a permitir que tratem as pessoas', INT(10), 'como objetos nem por mais um minuto!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', 'E pode apostar que a igreja não vai deixar', INT(10), 'passar batido também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_6#M_2#B_0>', 'Pelo bem deste pedido, e como membro do', INT(10), 'clero, vou fazer tudo o que puder pra garantir que', INT(10), 'esses seus planos não tenham futuro!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2d76e
    set_current_function("QSK201_06_00_END")
    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSK201_06_00', UNDEF(0x0), 'btl_QSK201_06_00', UNDEF(0x0)],
    )

#Instructions QSK201_06_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_QSK201_06_00', 'btl_QSK201_06_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2d79e
    set_current_function("QSK201_06_01")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7267), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-634.143798828125), UNDEF(0x0), FLOAT(4.106998443603516), UNDEF(0x0), FLOAT(-441.81298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-633.86279296875), UNDEF(0x0), FLOAT(4.093999862670898), UNDEF(0x0), FLOAT(-440.85693359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0728', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0728_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0728', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0728_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0728', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr0728_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr0728', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02545', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[7]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E[9]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E[9]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E[9]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E[9]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E[9]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E[9]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02005', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0310_c08Megane', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0310_c08Megane', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0310_c08Megane', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-629.073974609375), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.054931640625), UNDEF(0x0), FLOAT(243.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-627.23095703125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.4459228515625), UNDEF(0x0), FLOAT(253.3289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-628.171875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.8289794921875), UNDEF(0x0), FLOAT(261.5050048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-628.010986328125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-442.44091796875), UNDEF(0x0), FLOAT(271.3070068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-627.18701171875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-441.5379638671875), UNDEF(0x0), FLOAT(268.85791015625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), FLOAT(-507.2279052734375), UNDEF(0x0), FLOAT(3.6489992141723633), UNDEF(0x0), FLOAT(-357.18994140625), UNDEF(0x0), FLOAT(13.316997528076172), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), FLOAT(-643.58984375), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-441.7569580078125), UNDEF(0x0), FLOAT(102.52200317382812), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), FLOAT(-643.892822265625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-442.678955078125), UNDEF(0x0), FLOAT(81.65899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-634.23779296875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-441.93994140625), UNDEF(0x0), FLOAT(76.197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-635.199951171875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.2769775390625), UNDEF(0x0), FLOAT(337.1949462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-634.017822265625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-443.35595703125), UNDEF(0x0), FLOAT(288.9969482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-638.0498046875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-442.7279052734375), UNDEF(0x0), FLOAT(87.93798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-637.0908203125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.8929443359375), UNDEF(0x0), FLOAT(130.68896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-635.2939453125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.9649658203125), UNDEF(0x0), FLOAT(169.24298095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-636.643798828125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-444.5399169921875), UNDEF(0x0), FLOAT(188.36895751953125), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-633.8837890625), UNDEF(0x0), FLOAT(4.302999496459961), UNDEF(0x0), FLOAT(-441.8609619140625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Nocturnium Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'Geh... H-How did we...?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-628.280029296875), UNDEF(0x0), FLOAT(4.490999221801758), UNDEF(0x0), FLOAT(-441.1739501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.38599967956543), UNDEF(0x0), FLOAT(87.93099975585938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.046998977661133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-628.284912109375), UNDEF(0x0), FLOAT(4.474998474121094), UNDEF(0x0), FLOAT(-440.972900390625), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-643.62890625), UNDEF(0x0), FLOAT(4.158998489379883), UNDEF(0x0), FLOAT(-442.1959228515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.065999984741211), UNDEF(0x0), FLOAT(-123.30899047851562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9229998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-640.285888671875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.04296875), UNDEF(0x0), FLOAT(238.48797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-640.117919921875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-438.3070068359375), UNDEF(0x0), FLOAT(238.48797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-639.10888671875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-438.8948974609375), UNDEF(0x0), FLOAT(238.48797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-639.11181640625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.947998046875), UNDEF(0x0), FLOAT(238.48797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-640.155029296875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.9029541015625), UNDEF(0x0), FLOAT(238.48797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(8021), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8153), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "W-We're saved...?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '*sigh* Another debt owed to Arkride Solutions. And', UNDEF(0x0), INT(10), UNDEF(0x0), 'Fazil...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-642.059814453125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.1219482421875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-641.98779296875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.427001953125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-641.287841796875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.23291015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-640.86279296875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-441.0029296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-641.6298828125), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.8399658203125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-641.664794921875), UNDEF(0x0), FLOAT(4.730998992919922), UNDEF(0x0), FLOAT(-440.60498046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.51199722290039), UNDEF(0x0), FLOAT(68.6719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Guy was pretty worried about you, y'know.", UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'So make sure you apologize to him when you get', UNDEF(0x0), INT(10), UNDEF(0x0), 'back, all right?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "For this, and for the whole 'sneaking around without", UNDEF(0x0), INT(10), UNDEF(0x0), "telling him where you were going' thing, too.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(8153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'That is what started this issue, after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-643.822021484375), UNDEF(0x0), FLOAT(4.322999954223633), UNDEF(0x0), FLOAT(-442.5599365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.951999664306641), UNDEF(0x0), FLOAT(-149.00799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6489996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-642.010009765625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.1669921875), UNDEF(0x0), FLOAT(222.31695556640625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-642.2119140625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-439.48291015625), UNDEF(0x0), FLOAT(213.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-641.287841796875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.23291015625), UNDEF(0x0), FLOAT(239.93499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-640.86279296875), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-441.0029296875), UNDEF(0x0), FLOAT(239.93499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-641.556884765625), UNDEF(0x0), FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(-440.9169921875), UNDEF(0x0), FLOAT(226.656982421875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E[998[autoE8]]#M_2#B[03]>', UNDEF(0x0), "Urk... B-But, I was just out helping Nasri. I've been", UNDEF(0x0), INT(10), UNDEF(0x0), 'trying to repay him for what he did for me when I', UNDEF(0x0), INT(10), UNDEF(0x0), 'was still just a stray...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8021), UNDEF(0x0), '<#E[998[autoE8]]#M_2#B[30[autoB0]]>', UNDEF(0x0), "I mean, if he hadn't taught me how to pickpocket, I", UNDEF(0x0), INT(10), UNDEF(0x0), "would've starved to death years ago.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-641.8798828125), UNDEF(0x0), FLOAT(4.713998794555664), UNDEF(0x0), FLOAT(-440.3179931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.871999740600586), UNDEF(0x0), FLOAT(30.711997985839844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Feel like we should do something to help him,', UNDEF(0x0), INT(10), UNDEF(0x0), 'too, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Yeah. Doubt it'll be as simple as helping Sinem was.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Well, we won't accomplish anything just by standing", UNDEF(0x0), INT(10), UNDEF(0x0), "here. Let's head back to the city first.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40307), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Gotta hand these Nocturnium guys over to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'authorities, after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-534.296875), UNDEF(0x0), FLOAT(5.781999588012695), UNDEF(0x0), FLOAT(-347.7149658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-526.19482421875), UNDEF(0x0), FLOAT(4.281999588012695), UNDEF(0x0), FLOAT(-345.5579833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-536.155029296875), UNDEF(0x0), FLOAT(3.7679996490478516), UNDEF(0x0), FLOAT(-350.5198974609375), UNDEF(0x0), FLOAT(77.42398071289062), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-537.1689453125), UNDEF(0x0), FLOAT(3.7719993591308594), UNDEF(0x0), FLOAT(-349.9239501953125), UNDEF(0x0), FLOAT(63.032989501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-535.72802734375), UNDEF(0x0), FLOAT(3.790999412536621), UNDEF(0x0), FLOAT(-348.072998046875), UNDEF(0x0), FLOAT(63.4429931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-534.891845703125), UNDEF(0x0), FLOAT(3.8189992904663086), UNDEF(0x0), FLOAT(-349.62890625), UNDEF(0x0), FLOAT(69.1099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-535.326904296875), UNDEF(0x0), FLOAT(3.812999725341797), UNDEF(0x0), FLOAT(-348.8349609375), UNDEF(0x0), FLOAT(64.19598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), FLOAT(-536.558837890625), UNDEF(0x0), FLOAT(3.7869997024536133), UNDEF(0x0), FLOAT(-348.875), UNDEF(0x0), FLOAT(66.85498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), FLOAT(-535.599853515625), UNDEF(0x0), FLOAT(3.7799997329711914), UNDEF(0x0), FLOAT(-349.8070068359375), UNDEF(0x0), FLOAT(45.99198913574219), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-533.626953125), UNDEF(0x0), FLOAT(3.8509998321533203), UNDEF(0x0), FLOAT(-347.333984375), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-533.60595703125), UNDEF(0x0), FLOAT(3.8369998931884766), UNDEF(0x0), FLOAT(-348.972900390625), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-532.831787109375), UNDEF(0x0), FLOAT(3.8509998321533203), UNDEF(0x0), FLOAT(-348.802978515625), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-534.784912109375), UNDEF(0x0), FLOAT(3.8309993743896484), UNDEF(0x0), FLOAT(-347.489013671875), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-535.284912109375), UNDEF(0x0), FLOAT(3.807999610900879), UNDEF(0x0), FLOAT(-346.5699462890625), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-534.44189453125), UNDEF(0x0), FLOAT(3.8319997787475586), UNDEF(0x0), FLOAT(-346.534912109375), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-534.197021484375), UNDEF(0x0), FLOAT(3.8329992294311523), UNDEF(0x0), FLOAT(-348.48291015625), UNDEF(0x0), FLOAT(46.77299499511719), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-524.138916015625), UNDEF(0x0), FLOAT(4.072999954223633), UNDEF(0x0), FLOAT(-339.18701171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-525.1328125), UNDEF(0x0), FLOAT(4.018999099731445), UNDEF(0x0), FLOAT(-338.614013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-523.712890625), UNDEF(0x0), FLOAT(4.062999725341797), UNDEF(0x0), FLOAT(-336.7359619140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-522.885986328125), UNDEF(0x0), FLOAT(4.104000091552734), UNDEF(0x0), FLOAT(-338.2659912109375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-523.32080078125), UNDEF(0x0), FLOAT(4.091999053955078), UNDEF(0x0), FLOAT(-337.52490234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), FLOAT(-524.5439453125), UNDEF(0x0), FLOAT(4.040998458862305), UNDEF(0x0), FLOAT(-337.553955078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), FLOAT(-523.5859375), UNDEF(0x0), FLOAT(4.091999053955078), UNDEF(0x0), FLOAT(-338.4859619140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-516.284912109375), UNDEF(0x0), FLOAT(4.276998519897461), UNDEF(0x0), FLOAT(-331.033935546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-516.263916015625), UNDEF(0x0), FLOAT(4.2649993896484375), UNDEF(0x0), FLOAT(-332.6729736328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-515.489990234375), UNDEF(0x0), FLOAT(4.279998779296875), UNDEF(0x0), FLOAT(-332.5029296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-517.44287109375), UNDEF(0x0), FLOAT(4.255998611450195), UNDEF(0x0), FLOAT(-331.18896484375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-517.94287109375), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(-330.2698974609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-517.099853515625), UNDEF(0x0), FLOAT(4.268999099731445), UNDEF(0x0), FLOAT(-330.2349853515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-516.85498046875), UNDEF(0x0), FLOAT(4.258998870849609), UNDEF(0x0), FLOAT(-332.1829833984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-534.54296875), UNDEF(0x0), FLOAT(5.121999740600586), UNDEF(0x0), FLOAT(-346.27294921875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-510.3829345703125), UNDEF(0x0), FLOAT(3.7769994735717773), UNDEF(0x0), FLOAT(-355.2579345703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.73699951171875), UNDEF(0x0), FLOAT(-64.89797973632812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.369998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-510.4619140625), UNDEF(0x0), FLOAT(3.7769994735717773), UNDEF(0x0), FLOAT(-355.4259033203125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(110), UNDEF(0x0), '<#E_0#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), FLOAT(128.77398681640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), FLOAT(-500.5050048828125), UNDEF(0x0), FLOAT(3.602999687194824), UNDEF(0x0), FLOAT(-360.885986328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(8021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(8153), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(110), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK201_06_01

    CallFunction("EVENT_BEGIN", [INT(7267)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-634.143798828125), FLOAT(4.106998443603516), FLOAT(-441.81298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-633.86279296875), FLOAT(4.093999862670898), FLOAT(-440.85693359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(8021), '', '', INT(0)])
    CallFunction("chr_create", [INT(8153), '', '', INT(0)])
    CallFunction("chr_create", [INT(110), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0728', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0728_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0728', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0728_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0728', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr0728_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr0728', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8021), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8153), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(110), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40306), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEv02545'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvTaore1'])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvTaore2'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvTaore2'])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEvTaore1'])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvTaore3'])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvTaore3'])
    CallFunction("chr_face", [INT(40301), '#E[7]#M[2]#B_0'])
    CallFunction("chr_face", [INT(40302), '#E[9]#M[2]#B_0'])
    CallFunction("chr_face", [INT(40303), '#E[9]#M[2]#B_0'])
    CallFunction("chr_face", [INT(40304), '#E[9]#M[2]#B_0'])
    CallFunction("chr_face", [INT(40305), '#E[9]#M[2]#B_0'])
    CallFunction("chr_face", [INT(40306), '#E[9]#M[2]#B_0'])
    CallFunction("chr_face", [INT(40307), '#E[9]#M[2]#B_0'])
    CallFunction("CHR_SETARM", [INT(17), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(18), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(23), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(24), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40301), INT(3), 'AniAttachWeapon'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvBtlDeadLoop', INT(0)])
    CallFunction("chr_face", [INT(17), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8021), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(8153), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(8021), INT(2), 'AniEv02005'])
    Command("SetAnimation", [INT(8153), INT(2), 'AniEv02005'])
    Command("SetAnimation", [INT(40302), INT(3), 'AniDetachEqu0310_c08Megane'])
    Command("SetAnimation", [INT(40304), INT(3), 'AniDetachEqu0310_c08Megane'])
    Command("SetAnimation", [INT(40306), INT(3), 'AniDetachEqu0310_c08Megane'])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-629.073974609375), FLOAT(3.7170000076293945), FLOAT(-439.054931640625), FLOAT(243.9749755859375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-627.23095703125), FLOAT(3.7170000076293945), FLOAT(-439.4459228515625), FLOAT(253.3289794921875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-628.171875), FLOAT(3.7170000076293945), FLOAT(-440.8289794921875), FLOAT(261.5050048828125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-628.010986328125), FLOAT(3.7170000076293945), FLOAT(-442.44091796875), FLOAT(271.3070068359375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-627.18701171875), FLOAT(3.7170000076293945), FLOAT(-441.5379638671875), FLOAT(268.85791015625)])
    CallFunction("chr_set_pos", [INT(110), FLOAT(-507.2279052734375), FLOAT(3.6489992141723633), FLOAT(-357.18994140625), FLOAT(13.316997528076172)])
    CallFunction("chr_set_pos", [INT(8021), FLOAT(-643.58984375), FLOAT(3.7170000076293945), FLOAT(-441.7569580078125), FLOAT(102.52200317382812)])
    CallFunction("chr_set_pos", [INT(8153), FLOAT(-643.892822265625), FLOAT(3.7170000076293945), FLOAT(-442.678955078125), FLOAT(81.65899658203125)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-634.23779296875), FLOAT(3.7170000076293945), FLOAT(-441.93994140625), FLOAT(76.197998046875)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-635.199951171875), FLOAT(3.7170000076293945), FLOAT(-444.2769775390625), FLOAT(337.1949462890625)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-634.017822265625), FLOAT(3.7170000076293945), FLOAT(-443.35595703125), FLOAT(288.9969482421875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-638.0498046875), FLOAT(3.7170000076293945), FLOAT(-442.7279052734375), FLOAT(87.93798828125)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-637.0908203125), FLOAT(3.7170000076293945), FLOAT(-440.8929443359375), FLOAT(130.68896484375)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-635.2939453125), FLOAT(3.7170000076293945), FLOAT(-439.9649658203125), FLOAT(169.24298095703125)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-636.643798828125), FLOAT(3.7170000076293945), FLOAT(-444.5399169921875), FLOAT(188.36895751953125)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(40301), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-633.8837890625), FLOAT(4.302999496459961), FLOAT(-441.8609619140625), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-4.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_display_name", [INT(40301), 'Membro da Nocturnium'])
    Command("Cmd_text_06", [INT(40301), '<#E[9]#M_2#B_0>', 'Geh... C-Como foi que a gente...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-628.280029296875), FLOAT(4.490999221801758), FLOAT(-441.1739501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.38599967956543), FLOAT(87.93099975585938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.046998977661133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-628.284912109375), FLOAT(4.474998474121094), FLOAT(-440.972900390625), INT(10), INT(0), INT(-1)])
    Command("SetAnimation", [INT(40301), INT(3), 'AniDetachWeapon'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvTaore2'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm'])
    CallFunction("chr_face", [INT(17), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("camera_lookat", [FLOAT(-643.62890625), FLOAT(4.158998489379883), FLOAT(-442.1959228515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.065999984741211), FLOAT(-123.30899047851562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9229998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-640.285888671875), FLOAT(3.7170000076293945), FLOAT(-439.04296875), FLOAT(238.48797607421875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-640.117919921875), FLOAT(3.7170000076293945), FLOAT(-438.3070068359375), FLOAT(238.48797607421875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-639.10888671875), FLOAT(3.7170000076293945), FLOAT(-438.8948974609375), FLOAT(238.48797607421875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-639.11181640625), FLOAT(3.7170000076293945), FLOAT(-439.947998046875), FLOAT(238.48797607421875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-640.155029296875), FLOAT(3.7170000076293945), FLOAT(-439.9029541015625), FLOAT(238.48797607421875)])
    CallFunction("chr_look_chr", [INT(17), INT(8153), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(8021), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(8021), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(8021), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(8021), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8153), '<#E_8#M_2#B_0>', 'N-Nós estamos a salvos...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8021), '<#E_8#M_A#B_0>', '*suspiro* Mais uma dívida com a Soluções Arkride. E', INT(10), 'com o Fazil...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(17), FLOAT(-642.059814453125), FLOAT(3.7170000076293945), FLOAT(-440.1219482421875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(-641.98779296875), FLOAT(3.7170000076293945), FLOAT(-439.427001953125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-641.287841796875), FLOAT(3.7170000076293945), FLOAT(-440.23291015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-640.86279296875), FLOAT(3.7170000076293945), FLOAT(-441.0029296875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-641.6298828125), FLOAT(3.7170000076293945), FLOAT(-440.8399658203125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_108"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_108")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_109"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_109")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_110"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(23), LoadResult(0)])

    Label("Loc_110")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_111"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(24), LoadResult(0)])

    Label("Loc_111")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_112"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_112")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-641.664794921875), FLOAT(4.730998992919922), FLOAT(-440.60498046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.51199722290039), FLOAT(68.6719970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', 'O cara tava bem preocupado com você, sabia?'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8021), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8153), INT(23), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', 'Então trata de pedir desculpas pra ele quando você', INT(10), 'voltar, tá bom?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(8153), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', "Por isso, e por toda essa coisa de 'sair escondida", INT(10), "sem avisar pra onde ia' também."])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(8153), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(8153), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(8153), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(8153), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', 'Foi isso que começou esse problema, afinal de contas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-643.822021484375), FLOAT(4.322999954223633), FLOAT(-442.5599365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.951999664306641), FLOAT(-149.00799560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6489996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-642.010009765625), FLOAT(3.7170000076293945), FLOAT(-440.1669921875), FLOAT(222.31695556640625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-642.2119140625), FLOAT(3.7170000076293945), FLOAT(-439.48291015625), FLOAT(213.156005859375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-641.287841796875), FLOAT(3.7170000076293945), FLOAT(-440.23291015625), FLOAT(239.93499755859375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-640.86279296875), FLOAT(3.7170000076293945), FLOAT(-441.0029296875), FLOAT(239.93499755859375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-641.556884765625), FLOAT(3.7170000076293945), FLOAT(-440.9169921875), FLOAT(226.656982421875)])
    Command("Cmd_text_06", [INT(8021), '<#E[998[autoE8]]#M_2#B[03]>', 'Urk... M-Mas, eu só estava ajudando o Nasri. Tenho', INT(10), 'tentado retribuir o que ele fez por mim quando eu', INT(10), 'ainda era só uma garota de rua...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8021), '<#E[998[autoE8]]#M_2#B[30[autoB0]]>', 'Quer dizer, se ele não tivesse me ensinado a bater', INT(10), 'carteira, eu teria morrido de fome anos atrás.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-641.8798828125), FLOAT(4.713998794555664), FLOAT(-440.3179931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.871999740600586), FLOAT(30.711997985839844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(17), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.5)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', 'Sinto que a gente devia fazer algo pra ajudar', INT(10), 'ele também, mas...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', 'Pois é. Duvido que vai ser tão simples quanto', INT(10), 'ajudar a Sinem foi.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', 'Bem, não vamos conseguir nada só ficando parados', INT(10), 'aqui. Vamos voltar pra cidade primeiro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(40307), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', 'Temos que entregar esses caras da Nocturnium', INT(10), 'para as autoridades, afinal.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-534.296875), FLOAT(5.781999588012695), FLOAT(-347.7149658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-526.19482421875), FLOAT(4.281999588012695), FLOAT(-345.5579833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-536.155029296875), FLOAT(3.7679996490478516), FLOAT(-350.5198974609375), FLOAT(77.42398071289062)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-537.1689453125), FLOAT(3.7719993591308594), FLOAT(-349.9239501953125), FLOAT(63.032989501953125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-535.72802734375), FLOAT(3.790999412536621), FLOAT(-348.072998046875), FLOAT(63.4429931640625)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-534.891845703125), FLOAT(3.8189992904663086), FLOAT(-349.62890625), FLOAT(69.1099853515625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-535.326904296875), FLOAT(3.812999725341797), FLOAT(-348.8349609375), FLOAT(64.19598388671875)])
    CallFunction("chr_set_pos", [INT(8021), FLOAT(-536.558837890625), FLOAT(3.7869997024536133), FLOAT(-348.875), FLOAT(66.85498046875)])
    CallFunction("chr_set_pos", [INT(8153), FLOAT(-535.599853515625), FLOAT(3.7799997329711914), FLOAT(-349.8070068359375), FLOAT(45.99198913574219)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-533.626953125), FLOAT(3.8509998321533203), FLOAT(-347.333984375), FLOAT(46.77299499511719)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-533.60595703125), FLOAT(3.8369998931884766), FLOAT(-348.972900390625), FLOAT(46.77299499511719)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-532.831787109375), FLOAT(3.8509998321533203), FLOAT(-348.802978515625), FLOAT(46.77299499511719)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-534.784912109375), FLOAT(3.8309993743896484), FLOAT(-347.489013671875), FLOAT(46.77299499511719)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-535.284912109375), FLOAT(3.807999610900879), FLOAT(-346.5699462890625), FLOAT(46.77299499511719)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-534.44189453125), FLOAT(3.8319997787475586), FLOAT(-346.534912109375), FLOAT(46.77299499511719)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-534.197021484375), FLOAT(3.8329992294311523), FLOAT(-348.48291015625), FLOAT(46.77299499511719)])
    CallFunction("chr_look_reset", [INT(17), INT(0)])
    CallFunction("chr_look_reset", [INT(18), INT(0)])
    CallFunction("chr_look_reset", [INT(23), INT(0)])
    CallFunction("chr_look_reset", [INT(24), INT(0)])
    CallFunction("chr_look_reset", [INT(173), INT(0)])
    CallFunction("chr_look_reset", [INT(8021), INT(0)])
    CallFunction("chr_look_reset", [INT(8153), INT(0)])
    CallFunction("chr_face", [INT(17), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(8021), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(8153), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(8021), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(8153), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvWait'])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvWait'])
    CallFunction("chr_look_dir", [INT(40301), INT(-20), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40302), INT(-20), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40303), INT(-20), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40304), INT(-20), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40305), INT(-20), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40306), INT(-20), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(40307), INT(-20), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_move_to", [INT(17), FLOAT(-524.138916015625), FLOAT(4.072999954223633), FLOAT(-339.18701171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(-525.1328125), FLOAT(4.018999099731445), FLOAT(-338.614013671875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-523.712890625), FLOAT(4.062999725341797), FLOAT(-336.7359619140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-522.885986328125), FLOAT(4.104000091552734), FLOAT(-338.2659912109375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-523.32080078125), FLOAT(4.091999053955078), FLOAT(-337.52490234375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8021), FLOAT(-524.5439453125), FLOAT(4.040998458862305), FLOAT(-337.553955078125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8153), FLOAT(-523.5859375), FLOAT(4.091999053955078), FLOAT(-338.4859619140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-516.284912109375), FLOAT(4.276998519897461), FLOAT(-331.033935546875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-516.263916015625), FLOAT(4.2649993896484375), FLOAT(-332.6729736328125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-515.489990234375), FLOAT(4.279998779296875), FLOAT(-332.5029296875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-517.44287109375), FLOAT(4.255998611450195), FLOAT(-331.18896484375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40305), FLOAT(-517.94287109375), FLOAT(4.25), FLOAT(-330.2698974609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40306), FLOAT(-517.099853515625), FLOAT(4.268999099731445), FLOAT(-330.2349853515625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(40307), FLOAT(-516.85498046875), FLOAT(4.258998870849609), FLOAT(-332.1829833984375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_113"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_113")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_114"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_114")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_115"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(23), LoadResult(0)])

    Label("Loc_115")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_116"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(24), LoadResult(0)])

    Label("Loc_116")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_117"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_117")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_118"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(8021), LoadResult(0)])

    Label("Loc_118")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_119"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(8153), LoadResult(0)])

    Label("Loc_119")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_120"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40301), LoadResult(0)])

    Label("Loc_120")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_121"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40302), LoadResult(0)])

    Label("Loc_121")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_122"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40303), LoadResult(0)])

    Label("Loc_122")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_123"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40304), LoadResult(0)])

    Label("Loc_123")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_124"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40305), LoadResult(0)])

    Label("Loc_124")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_125"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40306), LoadResult(0)])

    Label("Loc_125")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_126"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40307), LoadResult(0)])

    Label("Loc_126")

    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-534.54296875), FLOAT(5.121999740600586), FLOAT(-346.27294921875), INT(3), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-510.3829345703125), FLOAT(3.7769994735717773), FLOAT(-355.2579345703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.73699951171875), FLOAT(-64.89797973632812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.369998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-510.4619140625), FLOAT(3.7769994735717773), FLOAT(-355.4259033203125), INT(20), INT(2), INT(-1)])
    CallFunction("chr_set_flag", [INT(110), INT(16)])
    CallFunction("chr_set_display_name", [INT(110), '???'])
    Command("Cmd_text_06", [INT(110), '<#E_0#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(110), ''])
    CallFunction("chr_turn_to", [INT(110), FLOAT(128.77398681640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_stop_turn", [INT(110)])
    CallFunction("chr_move_to", [INT(110), FLOAT(-500.5050048828125), FLOAT(3.602999687194824), FLOAT(-360.885986328125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_stop_move", [INT(8021), INT(0)])
    CallFunction("chr_stop_move", [INT(8153), INT(0)])
    CallFunction("chr_stop_move", [INT(110), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30752
    set_current_function("QSK201_06_01_END")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK201_06_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x307a3
    set_current_function("QSM005_00_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7740), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.63399887084961), UNDEF(0x0), FLOAT(14.366996765136719), UNDEF(0x0), FLOAT(-430.9439697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.536998748779297), UNDEF(0x0), FLOAT(-78.93899536132812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-9.619998931884766), UNDEF(0x0), FLOAT(12.187000274658203), UNDEF(0x0), FLOAT(-431.4169921875), UNDEF(0x0), FLOAT(274.781005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A fearsome foe is prowling around.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM005_00_00

    CallFunction("EVENT_BEGIN", [INT(7740)])
    CallFunction("camera_lookat", [FLOAT(-15.63399887084961), FLOAT(14.366996765136719), FLOAT(-430.9439697265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.536998748779297), FLOAT(-78.93899536132812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-9.619998931884766), FLOAT(12.187000274658203), FLOAT(-431.4169921875), FLOAT(274.781005859375)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("CHR_SETARM", [INT(23), INT(0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Um inimigo temível está rondando.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSM005_00_00_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30a76
    set_current_function("QSM005_00_00_END")
    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSM005_00_00', UNDEF(0x0), 'btl_QSM005_00_00', UNDEF(0x0), INT(128), UNDEF(0x0), INT(7741), UNDEF(0x0)],
    )

    add_struct(
	id = 210,
	nb_sth1 = 0x0,
	array2 = [INT(34855), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(12.92300033569336), UNDEF(0x0), FLOAT(13.555999755859375), UNDEF(0x0), FLOAT(-434.1099853515625), UNDEF(0x0), FLOAT(272.823974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(8.65999984741211), UNDEF(0x0), FLOAT(12.652999877929688), UNDEF(0x0), FLOAT(-430.1510009765625), UNDEF(0x0), FLOAT(337.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-87.17599487304688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM005_00_00_END

    CallFunction("QSM005_00_00_SELECT_00", [])
    CallFunction("QuestBattleFind", [INT(55)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_69", equal(LoadResult(0), INT(0)))
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSM005_00_00', 'btl_QSM005_00_00', INT(128), INT(7741)])
    JUMP('Loc_70')

    Label("Loc_69")

    CallFunction("reset_flag", [INT(34855)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(12.92300033569336), FLOAT(13.555999755859375), FLOAT(-434.1099853515625), FLOAT(272.823974609375)])
    CallFunction("game_set_vehicle_arrange_pos", [INT(20002), FLOAT(8.65999984741211), FLOAT(12.652999877929688), FLOAT(-430.1510009765625), FLOAT(337.6199951171875)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-87.17599487304688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])

    Label("Loc_70")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30ba3
    set_current_function("QSM005_00_00_SELECT_00")
    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 196,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 197,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 195,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 196,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 197,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 195,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions QSM005_00_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_71", equal(LoadResult(0), INT(-1)))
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
    JumpWhenFalse("Loc_72", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_73')

    Label("Loc_72")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_73")

    POP(4)

    Label("Loc_71")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30cf5
    set_current_function("QSM005_00_01")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7741), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM005_00_01

    CallFunction("EVENT_BEGIN", [INT(7741)])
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
#original file addr: 0x30dac
    set_current_function("QSM005_00_01_END")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(12.92300033569336), UNDEF(0x0), FLOAT(13.555999755859375), UNDEF(0x0), FLOAT(-434.1099853515625), UNDEF(0x0), FLOAT(272.823974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(8.65999984741211), UNDEF(0x0), FLOAT(12.652999877929688), UNDEF(0x0), FLOAT(-430.1510009765625), UNDEF(0x0), FLOAT(337.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-87.17599487304688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sys_event.FC_02B_04_CHECK_OK', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM005_00_01_END

    CallFunction("QuestBattleResult", [INT(55)])
    CallFunction("QuestEnd", [INT(55)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(12.92300033569336), FLOAT(13.555999755859375), FLOAT(-434.1099853515625), FLOAT(272.823974609375)])
    CallFunction("game_set_vehicle_arrange_pos", [INT(20002), FLOAT(8.65999984741211), FLOAT(12.652999877929688), FLOAT(-430.1510009765625), FLOAT(337.6199951171875)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-87.17599487304688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sys_event", "FC_02B_04_CHECK_OK", [INT(0)])
    JumpWhenFalse("Loc_74", isfalse(LoadResult(0)))
    CallFunction("EVENT_END", [])

    Label("Loc_74")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x30e98
    set_current_function("QSK302_02_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7542), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(345.198974609375), UNDEF(0x0), FLOAT(7.321998596191406), UNDEF(0x0), FLOAT(-497.4019775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-29.277000427246094), UNDEF(0x0), FLOAT(-48.970001220703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.91299819946289), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(347.304931640625), UNDEF(0x0), FLOAT(3.557999610900879), UNDEF(0x0), FLOAT(-498.135986328125), UNDEF(0x0), FLOAT(305.9329833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(346.4359130859375), UNDEF(0x0), FLOAT(3.675999641418457), UNDEF(0x0), FLOAT(-498.3399658203125), UNDEF(0x0), FLOAT(313.4609375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(346.9759521484375), UNDEF(0x0), FLOAT(3.607999801635742), UNDEF(0x0), FLOAT(-497.263916015625), UNDEF(0x0), FLOAT(299.6529541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(347.4879150390625), UNDEF(0x0), FLOAT(3.6459999084472656), UNDEF(0x0), FLOAT(-496.052978515625), UNDEF(0x0), FLOAT(284.958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(347.7679443359375), UNDEF(0x0), FLOAT(3.547999382019043), UNDEF(0x0), FLOAT(-496.8209228515625), UNDEF(0x0), FLOAT(296.10595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>The 'twins who support one another'... Should be", UNDEF(0x0), INT(10), UNDEF(0x0), 'them, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Oh, I get it. Two similar-looking rocks leaning', UNDEF(0x0), INT(10), UNDEF(0x0), 'against each other...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<K>They're 'twins who support one another'!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>So that means there's something hidden at the base of", UNDEF(0x0), INT(10), UNDEF(0x0), 'these rocks, right?!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<K>Let's get digging, S!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '<K>Yeah, yeah.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41220), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41220), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 224,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(340.5889892578125), UNDEF(0x0), FLOAT(5.841999053955078), UNDEF(0x0), FLOAT(-493.346923828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.16299819946289), UNDEF(0x0), FLOAT(-46.80999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8809995651245117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(340.5360107421875), UNDEF(0x0), FLOAT(4.508998870849609), UNDEF(0x0), FLOAT(-494.471923828125), UNDEF(0x0), FLOAT(5.261999130249023), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(340.02197265625), UNDEF(0x0), FLOAT(4.606998443603516), UNDEF(0x0), FLOAT(-493.8759765625), UNDEF(0x0), FLOAT(66.36398315429688), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(340.408935546875), UNDEF(0x0), FLOAT(4.599998474121094), UNDEF(0x0), FLOAT(-493.18701171875), UNDEF(0x0), FLOAT(147.6419677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(341.5789794921875), UNDEF(0x0), FLOAT(4.458000183105469), UNDEF(0x0), FLOAT(-493.1759033203125), UNDEF(0x0), FLOAT(259.00390625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(341.0050048828125), UNDEF(0x0), FLOAT(4.545000076293945), UNDEF(0x0), FLOAT(-492.98095703125), UNDEF(0x0), FLOAT(185.6300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachMemo', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(340.7178955078125), UNDEF(0x0), FLOAT(5.991998672485352), UNDEF(0x0), FLOAT(-493.4759521484375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(340.7178955078125), UNDEF(0x0), FLOAT(5.991998672485352), UNDEF(0x0), FLOAT(-493.4759521484375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(340.7178955078125), UNDEF(0x0), FLOAT(5.991998672485352), UNDEF(0x0), FLOAT(-493.4759521484375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(340.7178955078125), UNDEF(0x0), FLOAT(5.991998672485352), UNDEF(0x0), FLOAT(-493.4759521484375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(340.7178955078125), UNDEF(0x0), FLOAT(5.991998672485352), UNDEF(0x0), FLOAT(-493.4759521484375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After digging at the base of the rock formation, the', UNDEF(0x0), INT(10), UNDEF(0x0), 'group managed to uncover a small bottle containing a', UNDEF(0x0), INT(10), UNDEF(0x0), 'scrap of paper.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>It looks like another clue.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<K>I assume if we continue following his little', UNDEF(0x0), INT(10), UNDEF(0x0), "brainteasers, we'll eventually come upon the location", UNDEF(0x0), INT(10), UNDEF(0x0), 'of the treasure, yes?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Hah. Quite the well-designed experience.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>Well? What's it say?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>I'm getting to it, kid.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Let's see... Says the third clue is hidden in a 'place of", UNDEF(0x0), INT(10), UNDEF(0x0), "rest only accessible on the longest days'...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<KR>'The longest days' is probably referring to", UNDEF(0x0), INT(10), UNDEF(0x0), "summertime. But what 'place of rest' is only open", UNDEF(0x0), INT(10), UNDEF(0x0), 'during the summer?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<K>Hmm... Maybe we should think about what the', UNDEF(0x0), INT(10), UNDEF(0x0), 'summertime usually means for Tharbad?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>I mean, it's the season where it gets even hotter than", UNDEF(0x0), INT(10), UNDEF(0x0), 'usual, of course. But apart from that—', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<K>It's the rainy season, isn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), '<KR>Come to think of it, there was that big storm', UNDEF(0x0), INT(10), UNDEF(0x0), 'yesterday.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>So I guess maybe it IS the rainy season.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>That may be so, but a downpour like yesterday's was", UNDEF(0x0), INT(10), UNDEF(0x0), 'far from a usual occurrence.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>But at any rate, it's a place of rest that only appears in", UNDEF(0x0), INT(10), UNDEF(0x0), 'the Sandsea during the rainy season. Are we starting', UNDEF(0x0), INT(10), UNDEF(0x0), 'to get the picture?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>Think so, yeah.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>It's...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_02_00

    CallFunction("EVENT_BEGIN", [INT(7542)])
    CallFunction("camera_lookat", [FLOAT(345.198974609375), FLOAT(7.321998596191406), FLOAT(-497.4019775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-29.277000427246094), FLOAT(-48.970001220703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.91299819946289), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20002), INT(0), INT(0)])
    CallFunction("ONE_CAMERA_EV", [])
    CallFunction("CHR_ERASE", [INT(20002)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(347.304931640625), FLOAT(3.557999610900879), FLOAT(-498.135986328125), FLOAT(305.9329833984375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(346.4359130859375), FLOAT(3.675999641418457), FLOAT(-498.3399658203125), FLOAT(313.4609375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(346.9759521484375), FLOAT(3.607999801635742), FLOAT(-497.263916015625), FLOAT(299.6529541015625)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(347.4879150390625), FLOAT(3.6459999084472656), FLOAT(-496.052978515625), FLOAT(284.958984375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(347.7679443359375), FLOAT(3.547999382019043), FLOAT(-496.8209228515625), FLOAT(296.10595703125)])
    CallFunction("chr_look_dir", [INT(17), INT(35), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(18), INT(35), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(24), INT(35), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(173), INT(35), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(23), INT(35), INT(0), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', "<K>Os 'gêmeos que apoiam um ao outro'... Devem ser", INT(10), 'eles, certo?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiri', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', '<K>Ah, entendi. Duas rochas parecidas apoiadas', INT(10), 'uma na outra...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_0#B_0>', "<K>Elas são os 'gêmeos que apoiam um ao outro'!"])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(18), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', '<K>Então isso significa que tem algo escondido na base', INT(10), 'dessas rochas, né?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0>', '<K>Bora cavar, S!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_A#B_0>', '<K>Tá, tá bom.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41220), FLOAT(1.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41220), FLOAT(1.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("terminate", [INT(65535), INT(241)])
    CallFunction("camera_lookat", [FLOAT(340.5889892578125), FLOAT(5.841999053955078), FLOAT(-493.346923828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.16299819946289), FLOAT(-46.80999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8809995651245117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(340.5360107421875), FLOAT(4.508998870849609), FLOAT(-494.471923828125), FLOAT(5.261999130249023)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(340.02197265625), FLOAT(4.606998443603516), FLOAT(-493.8759765625), FLOAT(66.36398315429688)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(340.408935546875), FLOAT(4.599998474121094), FLOAT(-493.18701171875), FLOAT(147.6419677734375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(341.5789794921875), FLOAT(4.458000183105469), FLOAT(-493.1759033203125), FLOAT(259.00390625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(341.0050048828125), FLOAT(4.545000076293945), FLOAT(-492.98095703125), FLOAT(185.6300048828125)])
    CallFunction("chr_face", [INT(17), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachMemo', FLOAT(0.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvToridasiKamiLoop', FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(17), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(18), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(173), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(24), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(23), FLOAT(0.0)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(340.7178955078125), FLOAT(5.991998672485352), FLOAT(-493.4759521484375), INT(0)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(340.7178955078125), FLOAT(5.991998672485352), FLOAT(-493.4759521484375), INT(0)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(340.7178955078125), FLOAT(5.991998672485352), FLOAT(-493.4759521484375), INT(0)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(340.7178955078125), FLOAT(5.991998672485352), FLOAT(-493.4759521484375), INT(0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(340.7178955078125), FLOAT(5.991998672485352), FLOAT(-493.4759521484375), INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Após cavar na base da formação rochosa, o', INT(10), 'grupo conseguiu descobrir uma pequena garrafa contendo um', INT(10), 'pedaço de papel.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("ONE_CAMERA_EV", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSian', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_2#B_0>', '<K>Parece ser outra pista.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', '<K>Presumo que se continuarmos seguindo esses', INT(10), 'enigmas dele, eventualmente chegaremos à localização', INT(10), 'do tesouro, sim?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<K>Hah. Uma experiência muito bem projetada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0>', '<KR>E aí? O que diz?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', '<K>Já vou ler, garota.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', "<K>Vamos ver... Diz que a terceira pista está num 'local", INT(10), "de descanso acessível apenas nos dias mais longos'..."])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_0#B_0>', "<KR>'Os dias mais longos' provavelmente se refere ao", INT(10), "verão. Mas que 'local de descanso' só abre", INT(10), 'durante o verão?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(173), INT(17), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E[1]#M_2#B_0>', '<K>Hmm... Talvez devêssemos pensar no que o', INT(10), 'verão geralmente significa para Tharbad?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', '<K>Quero dizer, é a estação em que fica ainda mais quente', INT(10), 'que o normal, claro. Mas além disso—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', '<K>É a estação das chuvas, não é?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("EMO_PA", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_PA", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_2#B_0>', '<KR>Pensando bem, teve aquela grande tempestade', INT(10), 'ontem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', '<KR>Então acho que talvez SEJA a estação das chuvas.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', '<K>Pode até ser, mas um aguaceiro como o de ontem foi', INT(10), 'bem longe de ser algo comum.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<K>Mas de qualquer forma, é um local de descanso que só surge', INT(10), 'no Mar de Areia durante a estação chuvosa. Estamos começando', INT(10), 'a entender a ideia?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.5)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvToridasiKamiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', '<K>Acho que sim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', '<K>É...'])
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
#original file addr: 0x320d1
    set_current_function("QSK302_02_00_END")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(343.367919921875), UNDEF(0x0), FLOAT(4.101999282836914), UNDEF(0x0), FLOAT(-495.85791015625), UNDEF(0x0), FLOAT(115.0), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(352.3369140625), UNDEF(0x0), FLOAT(3.2639999389648438), UNDEF(0x0), FLOAT(-498.4739990234375), UNDEF(0x0), FLOAT(6.963998794555664), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_02_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(343.367919921875), FLOAT(4.101999282836914), FLOAT(-495.85791015625), FLOAT(115.0)])
    CallFunction("game_set_vehicle_arrange_pos", [INT(20002), FLOAT(352.3369140625), FLOAT(3.2639999389648438), FLOAT(-498.4739990234375), FLOAT(6.963998794555664)])
    CallFunction("camera_rotate", [FLOAT(5.0), FLOAT(-45.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x32176
    set_current_function("QSK302_03_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7543), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.5970001220703125), UNDEF(0x0), FLOAT(14.863998413085938), UNDEF(0x0), FLOAT(-191.6839599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.116996765136719), UNDEF(0x0), FLOAT(-32.938995361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.261999130249023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'system/shard_treasure', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-6.5989990234375), UNDEF(0x0), FLOAT(13.88699722290039), UNDEF(0x0), FLOAT(-192.8499755859375), UNDEF(0x0), FLOAT(335.9879150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-5.888999938964844), UNDEF(0x0), FLOAT(13.878997802734375), UNDEF(0x0), FLOAT(-192.51898193359375), UNDEF(0x0), FLOAT(326.5989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-5.23699951171875), UNDEF(0x0), FLOAT(13.877998352050781), UNDEF(0x0), FLOAT(-191.9169921875), UNDEF(0x0), FLOAT(313.2080078125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-7.38599967956543), UNDEF(0x0), FLOAT(13.854999542236328), UNDEF(0x0), FLOAT(-192.822998046875), UNDEF(0x0), FLOAT(340.044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-8.09000015258789), UNDEF(0x0), FLOAT(13.847999572753906), UNDEF(0x0), FLOAT(-192.9010009765625), UNDEF(0x0), FLOAT(339.429931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>A watering hole or an oasis. Either of the two would', UNDEF(0x0), INT(10), UNDEF(0x0), "qualify as a 'place of rest' in a desert, after all.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<K>Don't think there's usually a watering hole here. Least", UNDEF(0x0), INT(10), UNDEF(0x0), "not that I've heard.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>So this thing's shown up during the rainy season for", UNDEF(0x0), INT(10), UNDEF(0x0), 'the past hundred years, huh? Awfully reliable little', UNDEF(0x0), INT(10), UNDEF(0x0), 'thing.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<K>Hmm... We don't have any more specific hints on", UNDEF(0x0), INT(10), UNDEF(0x0), 'where to start looking for the clue, do we?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K>'Cause digging around the entire watering hole would", UNDEF(0x0), INT(10), UNDEF(0x0), 'be a huuuge pain in the butt.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousa', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>...Might be cheating, but I think I'm gonna rely on", UNDEF(0x0), INT(10), UNDEF(0x0), 'some tech for this one.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 224,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.439998626708984), UNDEF(0x0), FLOAT(14.134998321533203), UNDEF(0x0), FLOAT(-190.501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0369997024536133), UNDEF(0x0), FLOAT(126.82098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.49899959564209), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlcom.ShardSearchEV', UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.910999298095703), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.910999298095703), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.910999298095703), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.910999298095703), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.910999298095703), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.910999298095703), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Oh! It looks like the only place a man-made object', UNDEF(0x0), INT(10), UNDEF(0x0), 'could be buried is over there!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "<KR>All right! Let's get digging!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "<KR>You're really getting into this, huh, S?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "<KR>Kinda feels like I'm starting to rub off on you! That's", UNDEF(0x0), INT(10), UNDEF(0x0), 'sooo adorable!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41220), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41220), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachPhone', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-15.417999267578125), UNDEF(0x0), FLOAT(14.064998626708984), UNDEF(0x0), FLOAT(-191.407958984375), UNDEF(0x0), FLOAT(28.73699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-15.673999786376953), UNDEF(0x0), FLOAT(14.034000396728516), UNDEF(0x0), FLOAT(-190.62298583984375), UNDEF(0x0), FLOAT(87.49798583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-14.657997131347656), UNDEF(0x0), FLOAT(13.884998321533203), UNDEF(0x0), FLOAT(-190.25799560546875), UNDEF(0x0), FLOAT(193.93695068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-14.099998474121094), UNDEF(0x0), FLOAT(13.888999938964844), UNDEF(0x0), FLOAT(-190.9849853515625), UNDEF(0x0), FLOAT(301.5089111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-14.605998992919922), UNDEF(0x0), FLOAT(13.986000061035156), UNDEF(0x0), FLOAT(-191.4549560546875), UNDEF(0x0), FLOAT(341.2479248046875), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.764999389648438), UNDEF(0x0), FLOAT(15.195999145507812), UNDEF(0x0), FLOAT(-190.718994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.39699935913086), UNDEF(0x0), FLOAT(15.487998962402344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.670999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachMemo', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-14.640998840332031), UNDEF(0x0), FLOAT(15.263999938964844), UNDEF(0x0), FLOAT(-190.65399169921875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After digging in a section of sand near the oasis, the', UNDEF(0x0), INT(10), UNDEF(0x0), 'group uncovered a pot containing a scrap of paper.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<KR>Let's see... Looks like the final clue.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>'My treasure lies in the center of a ring woven by", UNDEF(0x0), INT(10), UNDEF(0x0), "guiding sunlight.'", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<KR>'Guiding sunlight'...? What the heck's that supposed", UNDEF(0x0), INT(10), UNDEF(0x0), 'to mean?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<K>Hm. In the past, people used the position of the sun', UNDEF(0x0), INT(10), UNDEF(0x0), 'and stars to determine direction and tell time.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Perhaps that's what it could be referring to?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<KR>Then maybe it wants us to find something that can be', UNDEF(0x0), INT(10), UNDEF(0x0), 'used to measure the time of day. Like a sundial...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_0#B_0>', UNDEF(0x0), '<K>Oh. Like those things we saw earlier?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>You know, those big rock pillars that stick straight up', UNDEF(0x0), INT(10), UNDEF(0x0), "out of the sand. They're pretty common in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Sandsea.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>Yeah, they're all over the place... Heard they were", UNDEF(0x0), INT(10), UNDEF(0x0), 'shaped like that by the wind.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<KR>Definitely wouldn't be surprised to hear about", UNDEF(0x0), INT(10), UNDEF(0x0), "merchant caravans using 'em as sundials or landmarks", UNDEF(0x0), INT(10), UNDEF(0x0), 'or something.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<K>Then perhaps our next task should be to seek out a', UNDEF(0x0), INT(10), UNDEF(0x0), 'group of these pillars that stand in a circle.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "<KR>All right, gang, we're heading to the finish line! The", UNDEF(0x0), INT(10), UNDEF(0x0), "treasure's so close, I can practically taste it!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), "<KR>Wait for us, my sweet! We're on our way!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_03_00

    CallFunction("EVENT_BEGIN", [INT(7543)])
    CallFunction("camera_lookat", [FLOAT(-6.5970001220703125), FLOAT(14.863998413085938), FLOAT(-191.6839599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.116996765136719), FLOAT(-32.938995361328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.261999130249023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'system/shard_treasure', INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20002), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(17), INT(-15), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(18), INT(-15), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(23), INT(-15), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(24), INT(-15), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(173), INT(-15), INT(0), INT(0)])
    CallFunction("ONE_CAMERA_EV", [])
    CallFunction("CHR_ERASE", [INT(20002)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-6.5989990234375), FLOAT(13.88699722290039), FLOAT(-192.8499755859375), FLOAT(335.9879150390625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-5.888999938964844), FLOAT(13.878997802734375), FLOAT(-192.51898193359375), FLOAT(326.5989990234375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-5.23699951171875), FLOAT(13.877998352050781), FLOAT(-191.9169921875), FLOAT(313.2080078125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-7.38599967956543), FLOAT(13.854999542236328), FLOAT(-192.822998046875), FLOAT(340.044921875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-8.09000015258789), FLOAT(13.847999572753906), FLOAT(-192.9010009765625), FLOAT(339.429931640625)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', "<KR>Um olho d'água ou um oásis. Qualquer um dos dois", INT(10), "qualificaria como um 'local de descanso' num deserto, afinal."])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.5)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTeburi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', "<K>Não acho que costuma ter um olho d'água aqui. Pelo", INT(10), 'menos não que eu tenha ouvido falar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<K>Então essa coisa aparece durante a estação das chuvas há', INT(10), 'cem anos, hein? Coisinha extremamente confiável.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_AROUND_R", [INT(18), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', '<K>Hmm... Nós não temos nenhuma dica mais específica de', INT(10), 'onde começar a procurar pela pista, temos?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_2#B_0>', "<K>Porque cavar ao redor de todo o olho d'água seria", INT(10), 'um pé no saco gigaaante.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(23), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvPhoneSousa', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', '<K>...Pode ser trapaça, mas acho que vou confiar em', INT(10), 'um pouco de tecnologia pra essa aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("terminate", [INT(65535), INT(241)])
    CallFunction("camera_lookat", [FLOAT(-13.439998626708984), FLOAT(14.134998321533203), FLOAT(-190.501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.0369997024536133), FLOAT(126.82098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.49899959564209), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(60.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvPhoneSousaEnd', INT(-1), FLOAT(1.0), INT(64)])
    CallFunctionFromAnotherScript("btlcom", "ShardSearchEV", [INT(23), INT(0), FLOAT(-1.0)])
    CallFunction("game_set_shard_search_chr_color", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), FLOAT(-14.657997131347656), FLOAT(13.910999298095703), FLOAT(-190.25799560546875), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-14.657997131347656), FLOAT(13.910999298095703), FLOAT(-190.25799560546875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-14.657997131347656), FLOAT(13.910999298095703), FLOAT(-190.25799560546875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-14.657997131347656), FLOAT(13.910999298095703), FLOAT(-190.25799560546875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-14.657997131347656), FLOAT(13.910999298095703), FLOAT(-190.25799560546875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-14.657997131347656), FLOAT(13.910999298095703), FLOAT(-190.25799560546875), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', '<KR>Ah! Parece que o único lugar onde um objeto feito pelo', INT(10), 'homem poderia estar enterrado é logo ali!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_A#B_0>', '<KR>Beleza! Vamos cavar!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(17), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_0#B_0>', '<KR>Você tá mesmo empolgado com isso, hein, S?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_0#B_0>', '<KR>Parece que estou começando a te influenciar! Isso é', INT(10), 'tããão adorável!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("game_shard_search_end", [FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(41220), FLOAT(1.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41220), FLOAT(1.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(17), INT(0)])
    CallFunction("chr_look_reset", [INT(18), INT(0)])
    CallFunction("chr_look_reset", [INT(23), INT(0)])
    CallFunction("chr_look_reset", [INT(24), INT(0)])
    CallFunction("chr_look_reset", [INT(173), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [INT(23), INT(3), 'AniDetachPhone'])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-15.417999267578125), FLOAT(14.064998626708984), FLOAT(-191.407958984375), FLOAT(28.73699951171875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-15.673999786376953), FLOAT(14.034000396728516), FLOAT(-190.62298583984375), FLOAT(87.49798583984375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-14.657997131347656), FLOAT(13.884998321533203), FLOAT(-190.25799560546875), FLOAT(193.93695068359375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-14.099998474121094), FLOAT(13.888999938964844), FLOAT(-190.9849853515625), FLOAT(301.5089111328125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-14.605998992919922), FLOAT(13.986000061035156), FLOAT(-191.4549560546875), FLOAT(341.2479248046875)])
    CallFunction("camera_lookat", [FLOAT(-14.764999389648438), FLOAT(15.195999145507812), FLOAT(-190.718994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.39699935913086), FLOAT(15.487998962402344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.670999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(23), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(23), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(23), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(23), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(17), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(3), 'AniAttachMemo', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvToridasiKamiLoop', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-14.640998840332031), FLOAT(15.263999938964844), FLOAT(-190.65399169921875), INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Depois de cavar em uma parte da areia perto do oásis, o', INT(10), 'grupo descobriu um pote contendo um pedaço de papel.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("ONE_CAMERA_EV", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', '<KR>Vamos ver... Parece ser a pista final.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', "<KR>'Meu tesouro jaz no centro de um anel tecido pela", INT(10), "luz guia do sol.'"])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0>', "<KR>'Luz guia do sol'...? O que diabos isso deveria", INT(10), 'significar?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(17), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', '<K>Hm. No passado, as pessoas usavam a posição do sol', INT(10), 'e das estrelas pra determinar a direção e saber as horas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<K>Talvez seja a isso que ele esteja se referindo?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_2#B_0>', '<KR>Então talvez ele queira que a gente encontre algo que possa', INT(10), 'ser usado pra medir a hora do dia. Tipo um relógio de sol...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTeburiRyote', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_0#B_0>', '<K>Ah. Tipo aquelas coisas que vimos mais cedo?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', '<K>Sabe, aqueles pilares de pedra grandes que saem direto', INT(10), 'da areia. Eles são bem comuns no', INT(10), 'Mar de Areia.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#L_0#G[2]#M_2#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumiEnd'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSianEnd'])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.5)])
    CallFunction("EMO_PA", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_PA", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvToridasiKamiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<KR>É, tem eles por toda parte... Ouvi dizer que foram', INT(10), 'moldados assim pelo vento.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', '<KR>Com certeza não ficaria surpresa de ouvir sobre', INT(10), 'caravanas de mercadores usando eles como relógios de sol ou pontos', INT(10), 'de referência.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(24), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', '<K>Então talvez nossa próxima tarefa deva ser procurar por um', INT(10), 'grupo desses pilares que estejam em círculo.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(18), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvGyuRyote', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_4#B_0>', '<KR>Muito bem, galera, estamos indo pra linha de chegada! O', INT(10), 'tesouro tá tão perto que quase posso sentir o gosto!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_4#B_0>', '<KR>Espere por nós, meu doce! Estamos a caminho!'])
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
#original file addr: 0x33af9
    set_current_function("QSK302_03_00_END")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-13.958999633789062), UNDEF(0x0), FLOAT(14.131999969482422), UNDEF(0x0), FLOAT(-193.88494873046875), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(-10.75), UNDEF(0x0), FLOAT(14.62399673461914), UNDEF(0x0), FLOAT(-200.7249755859375), UNDEF(0x0), FLOAT(40.670989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_03_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-13.958999633789062), FLOAT(14.131999969482422), FLOAT(-193.88494873046875), FLOAT(150.0)])
    CallFunction("game_set_vehicle_arrange_pos", [INT(20002), FLOAT(-10.75), FLOAT(14.62399673461914), FLOAT(-200.7249755859375), FLOAT(40.670989990234375)])
    CallFunction("camera_rotate", [FLOAT(5.0), FLOAT(-15.0), FLOAT(-0.0), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33b9e
    set_current_function("QSK302_04_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7544), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-295.6448974609375), UNDEF(0x0), FLOAT(15.979000091552734), UNDEF(0x0), FLOAT(-559.544921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.376998901367188), UNDEF(0x0), FLOAT(-108.09597778320312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.03999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e47evt05', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-296.97998046875), UNDEF(0x0), FLOAT(7.739999771118164), UNDEF(0x0), FLOAT(-551.2578125), UNDEF(0x0), FLOAT(220.88995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-296.698974609375), UNDEF(0x0), FLOAT(7.717998504638672), UNDEF(0x0), FLOAT(-551.927001953125), UNDEF(0x0), FLOAT(220.88995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-295.2279052734375), UNDEF(0x0), FLOAT(7.756999969482422), UNDEF(0x0), FLOAT(-552.099853515625), UNDEF(0x0), FLOAT(220.88995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-294.1519775390625), UNDEF(0x0), FLOAT(7.86199951171875), UNDEF(0x0), FLOAT(-553.6279296875), UNDEF(0x0), FLOAT(220.88995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-294.5909423828125), UNDEF(0x0), FLOAT(7.834999084472656), UNDEF(0x0), FLOAT(-552.841796875), UNDEF(0x0), FLOAT(220.88995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-318.91796875), UNDEF(0x0), FLOAT(6.413999557495117), UNDEF(0x0), FLOAT(-539.39697265625), UNDEF(0x0), FLOAT(158.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-320.64599609375), UNDEF(0x0), FLOAT(6.413999557495117), UNDEF(0x0), FLOAT(-539.60595703125), UNDEF(0x0), FLOAT(158.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-319.2529296875), UNDEF(0x0), FLOAT(6.413999557495117), UNDEF(0x0), FLOAT(-538.718994140625), UNDEF(0x0), FLOAT(158.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-320.805908203125), UNDEF(0x0), FLOAT(6.413999557495117), UNDEF(0x0), FLOAT(-538.784912109375), UNDEF(0x0), FLOAT(158.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-319.8739013671875), UNDEF(0x0), FLOAT(6.413999557495117), UNDEF(0x0), FLOAT(-538.474853515625), UNDEF(0x0), FLOAT(158.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-319.75), UNDEF(0x0), FLOAT(6.413999557495117), UNDEF(0x0), FLOAT(-539.593994140625), UNDEF(0x0), FLOAT(158.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-318.8209228515625), UNDEF(0x0), FLOAT(8.616996765136719), UNDEF(0x0), FLOAT(-539.5048828125), UNDEF(0x0), FLOAT(222.07196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-320.8629150390625), UNDEF(0x0), FLOAT(4.508998870849609), UNDEF(0x0), FLOAT(-577.010009765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.832000732421875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<K>'A ring woven by guiding sunlight'... Think we found", UNDEF(0x0), INT(10), UNDEF(0x0), 'it, folks!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-296.0050048828125), UNDEF(0x0), FLOAT(8.941997528076172), UNDEF(0x0), FLOAT(-552.072021484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.542999267578125), UNDEF(0x0), FLOAT(83.26397705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.677999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_4#B_0>', UNDEF(0x0), "Oho! And I bet the treasure's right smack-dab in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'middle, too!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "All right, I'm gonna check it out first!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-319.0458984375), UNDEF(0x0), FLOAT(6.322999954223633), UNDEF(0x0), FLOAT(-574.846923828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-320.8629150390625), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-577.010009765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-319.8179931640625), UNDEF(0x0), FLOAT(6.3470001220703125), UNDEF(0x0), FLOAT(-575.94091796875), UNDEF(0x0), FLOAT(237.97296142578125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-320.6239013671875), UNDEF(0x0), FLOAT(6.3639984130859375), UNDEF(0x0), FLOAT(-575.705810546875), UNDEF(0x0), FLOAT(203.281982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-318.722900390625), UNDEF(0x0), FLOAT(6.256999969482422), UNDEF(0x0), FLOAT(-576.036865234375), UNDEF(0x0), FLOAT(249.82696533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-318.3070068359375), UNDEF(0x0), FLOAT(6.404998779296875), UNDEF(0x0), FLOAT(-576.954833984375), UNDEF(0x0), FLOAT(305.1119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-319.365966796875), UNDEF(0x0), FLOAT(6.442998886108398), UNDEF(0x0), FLOAT(-576.798828125), UNDEF(0x0), FLOAT(245.7550048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-319.3590087890625), UNDEF(0x0), FLOAT(8.53499984741211), UNDEF(0x0), FLOAT(-539.955810546875), UNDEF(0x0), FLOAT(226.449951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-321.1090087890625), UNDEF(0x0), FLOAT(8.446998596191406), UNDEF(0x0), FLOAT(-540.577880859375), UNDEF(0x0), FLOAT(225.2550048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-320.02197265625), UNDEF(0x0), FLOAT(8.608997344970703), UNDEF(0x0), FLOAT(-539.435791015625), UNDEF(0x0), FLOAT(217.11700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-321.1219482421875), UNDEF(0x0), FLOAT(8.484996795654297), UNDEF(0x0), FLOAT(-539.60888671875), UNDEF(0x0), FLOAT(211.20697021484375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-320.656005859375), UNDEF(0x0), FLOAT(8.580997467041016), UNDEF(0x0), FLOAT(-539.157958984375), UNDEF(0x0), FLOAT(208.21197509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-320.1639404296875), UNDEF(0x0), FLOAT(8.493999481201172), UNDEF(0x0), FLOAT(-540.161865234375), UNDEF(0x0), FLOAT(216.1009521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-318.8209228515625), UNDEF(0x0), FLOAT(8.615997314453125), UNDEF(0x0), FLOAT(-539.5048828125), UNDEF(0x0), FLOAT(222.07196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-320.8209228515625), UNDEF(0x0), FLOAT(6.93699836730957), UNDEF(0x0), FLOAT(-576.796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-320.8209228515625), UNDEF(0x0), FLOAT(6.93699836730957), UNDEF(0x0), FLOAT(-576.796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-320.8209228515625), UNDEF(0x0), FLOAT(6.93699836730957), UNDEF(0x0), FLOAT(-576.796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-320.8209228515625), UNDEF(0x0), FLOAT(6.93699836730957), UNDEF(0x0), FLOAT(-576.796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-320.8209228515625), UNDEF(0x0), FLOAT(6.93699836730957), UNDEF(0x0), FLOAT(-576.796875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.7659912109375), UNDEF(0x0), FLOAT(6.814998626708984), UNDEF(0x0), FLOAT(-576.73193359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.24800109863281), UNDEF(0x0), FLOAT(-148.0379638671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8249998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41220), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41220), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41263), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.413999557495117), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-319.5369873046875), UNDEF(0x0), FLOAT(7.465999603271484), UNDEF(0x0), FLOAT(-576.178955078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.871997833251953), UNDEF(0x0), FLOAT(60.96199035644531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "Hah. Didn't actually think we'd find anything.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'It seems we were right to take this gamble.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.3179931640625), UNDEF(0x0), FLOAT(7.529998779296875), UNDEF(0x0), FLOAT(-575.7978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.807999610900879), UNDEF(0x0), FLOAT(-33.79798889160156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3879995346069336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_0#B_0><K>', UNDEF(0x0), "I wonder what's inside! C'mon, let's open it, Nadia!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Sure, of course—at least, that's what I'd like to say.", UNDEF(0x0), INT(10), UNDEF(0x0), 'But...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(357.2119140625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-318.701904296875), UNDEF(0x0), FLOAT(6.254999160766602), UNDEF(0x0), FLOAT(-575.27001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.047998428344727), UNDEF(0x0), FLOAT(174.32196044921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.136993408203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-318.4139404296875), UNDEF(0x0), FLOAT(6.267999649047852), UNDEF(0x0), FLOAT(-575.242919921875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(150.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0><K>', UNDEF(0x0), "We know you're there, you creeps. So why don't you", UNDEF(0x0), INT(10), UNDEF(0x0), 'come on out already?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-319.6820068359375), UNDEF(0x0), FLOAT(7.684999465942383), UNDEF(0x0), FLOAT(-576.012939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.4720001220703125), UNDEF(0x0), FLOAT(131.001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.37399959564209), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(62991), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.343999981880188), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(353.0699462890625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(314.06494140625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(356.5399169921875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "All that sneaking around you were doing wasn't as", UNDEF(0x0), INT(10), UNDEF(0x0), 'subtle as you thought it was. Just FYI.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "Jig's up. Might as well show your faces, yeah?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Tch. Guess we don't got much choice...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.751953125), UNDEF(0x0), FLOAT(6.57499885559082), UNDEF(0x0), FLOAT(-566.081787109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-323.7999267578125), UNDEF(0x0), FLOAT(6.765998840332031), UNDEF(0x0), FLOAT(-570.847900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-321.408935546875), UNDEF(0x0), FLOAT(7.4720001220703125), UNDEF(0x0), FLOAT(-565.7138671875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-321.5489501953125), UNDEF(0x0), FLOAT(6.387998580932617), UNDEF(0x0), FLOAT(-574.6669921875), UNDEF(0x0), FLOAT(0.343999981880188), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-322.7449951171875), UNDEF(0x0), FLOAT(6.458000183105469), UNDEF(0x0), FLOAT(-575.156982421875), UNDEF(0x0), FLOAT(0.5929999351501465), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-320.06396484375), UNDEF(0x0), FLOAT(6.304998397827148), UNDEF(0x0), FLOAT(-574.36083984375), UNDEF(0x0), FLOAT(353.0699462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-318.6339111328125), UNDEF(0x0), FLOAT(6.257999420166016), UNDEF(0x0), FLOAT(-575.10302734375), UNDEF(0x0), FLOAT(357.3299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-320.7359619140625), UNDEF(0x0), FLOAT(6.366998672485352), UNDEF(0x0), FLOAT(-575.621826171875), UNDEF(0x0), FLOAT(358.9678955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-321.1959228515625), UNDEF(0x0), FLOAT(6.571998596191406), UNDEF(0x0), FLOAT(-563.81591796875), UNDEF(0x0), FLOAT(172.97998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-319.85400390625), UNDEF(0x0), FLOAT(6.663999557495117), UNDEF(0x0), FLOAT(-562.469970703125), UNDEF(0x0), FLOAT(172.97998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-322.9329833984375), UNDEF(0x0), FLOAT(6.736000061035156), UNDEF(0x0), FLOAT(-561.536865234375), UNDEF(0x0), FLOAT(172.97998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-320.887939453125), UNDEF(0x0), FLOAT(6.774999618530273), UNDEF(0x0), FLOAT(-560.9189453125), UNDEF(0x0), FLOAT(172.97998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-323.469970703125), UNDEF(0x0), FLOAT(6.672998428344727), UNDEF(0x0), FLOAT(-563.185791015625), UNDEF(0x0), FLOAT(172.97998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-318.8399658203125), UNDEF(0x0), FLOAT(6.592998504638672), UNDEF(0x0), FLOAT(-563.43896484375), UNDEF(0x0), FLOAT(172.97998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-321.85693359375), UNDEF(0x0), FLOAT(6.677000045776367), UNDEF(0x0), FLOAT(-562.3408203125), UNDEF(0x0), FLOAT(175.5780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-320.9580078125), UNDEF(0x0), FLOAT(6.48699951171875), UNDEF(0x0), FLOAT(-565.7490234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-319.54296875), UNDEF(0x0), FLOAT(6.467998504638672), UNDEF(0x0), FLOAT(-564.989990234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-322.41796875), UNDEF(0x0), FLOAT(6.576999664306641), UNDEF(0x0), FLOAT(-565.720947265625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-320.490966796875), UNDEF(0x0), FLOAT(6.525999069213867), UNDEF(0x0), FLOAT(-564.138916015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-323.2069091796875), UNDEF(0x0), FLOAT(6.576000213623047), UNDEF(0x0), FLOAT(-565.31591796875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-318.6129150390625), UNDEF(0x0), FLOAT(6.51099967956543), UNDEF(0x0), FLOAT(-565.281005859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-321.6019287109375), UNDEF(0x0), FLOAT(6.566999435424805), UNDEF(0x0), FLOAT(-564.5009765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_0#M_0#B_0><K>', UNDEF(0x0), "Aren't these guys...?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-321.4359130859375), UNDEF(0x0), FLOAT(7.665998458862305), UNDEF(0x0), FLOAT(-575.1298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.293998718261719), UNDEF(0x0), FLOAT(94.85598754882812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.366999626159668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-320.9580078125), UNDEF(0x0), FLOAT(6.483999252319336), UNDEF(0x0), FLOAT(-565.7490234375), UNDEF(0x0), FLOAT(176.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-319.54296875), UNDEF(0x0), FLOAT(6.487998962402344), UNDEF(0x0), FLOAT(-564.989990234375), UNDEF(0x0), FLOAT(176.39996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-322.41796875), UNDEF(0x0), FLOAT(6.547998428344727), UNDEF(0x0), FLOAT(-565.720947265625), UNDEF(0x0), FLOAT(176.40399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-320.490966796875), UNDEF(0x0), FLOAT(6.549999237060547), UNDEF(0x0), FLOAT(-564.138916015625), UNDEF(0x0), FLOAT(176.4169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-323.2069091796875), UNDEF(0x0), FLOAT(6.593999862670898), UNDEF(0x0), FLOAT(-565.31591796875), UNDEF(0x0), FLOAT(176.41595458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-318.6129150390625), UNDEF(0x0), FLOAT(6.465000152587891), UNDEF(0x0), FLOAT(-565.281005859375), UNDEF(0x0), FLOAT(176.4439697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-321.6019287109375), UNDEF(0x0), FLOAT(6.548999786376953), UNDEF(0x0), FLOAT(-564.5009765625), UNDEF(0x0), FLOAT(176.708984375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0><KR>', UNDEF(0x0), "Bugbear... A group consisting of so-called 'jaeger", UNDEF(0x0), INT(10), UNDEF(0x0), "dropouts.'", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0><KR>', UNDEF(0x0), "I suppose I had heard they'd ended up in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Republic recently.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_A#M_0#B_0><K>', UNDEF(0x0), 'So, what exactly do you buggie-boos or whatever', UNDEF(0x0), INT(10), UNDEF(0x0), 'want with us?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.251953125), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-565.387939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.253997802734375), UNDEF(0x0), FLOAT(47.4119873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.219999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_0#M_6#B_0>', UNDEF(0x0), "That's 'bugbear' to you, kid! Sheesh, first the fixers,", UNDEF(0x0), INT(10), UNDEF(0x0), "now you guys... I know you're getting it wrong on", UNDEF(0x0), INT(10), UNDEF(0x0), 'purpose!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukase', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Anyway, if you don't wanna get hurt, you'll give us", UNDEF(0x0), INT(10), UNDEF(0x0), 'that there treasure, you hear?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'No hard feelings. We just need the money.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.97998046875), UNDEF(0x0), FLOAT(7.099998474121094), UNDEF(0x0), FLOAT(-566.120849609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.934000015258789), UNDEF(0x0), FLOAT(8.1719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.70699691772461), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), '(Awfully bold of them...)', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0><KR>', UNDEF(0x0), "(Got a feeling they don't quite know who they're", UNDEF(0x0), INT(10), UNDEF(0x0), 'dealing with...)', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.0360107421875), UNDEF(0x0), FLOAT(7.893999099731445), UNDEF(0x0), FLOAT(-574.302978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.694000244140625), UNDEF(0x0), FLOAT(137.2919921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.931999921798706), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukaseEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-320.9569091796875), UNDEF(0x0), FLOAT(6.493999481201172), UNDEF(0x0), FLOAT(-565.7529296875), UNDEF(0x0), FLOAT(179.8919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-319.7259521484375), UNDEF(0x0), FLOAT(6.451999664306641), UNDEF(0x0), FLOAT(-565.4169921875), UNDEF(0x0), FLOAT(179.88800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(-322.41796875), UNDEF(0x0), FLOAT(6.5579986572265625), UNDEF(0x0), FLOAT(-565.720947265625), UNDEF(0x0), FLOAT(179.8919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-320.490966796875), UNDEF(0x0), FLOAT(6.531999588012695), UNDEF(0x0), FLOAT(-564.138916015625), UNDEF(0x0), FLOAT(179.90496826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-323.68701171875), UNDEF(0x0), FLOAT(6.612998962402344), UNDEF(0x0), FLOAT(-565.345947265625), UNDEF(0x0), FLOAT(179.90399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(-318.6129150390625), UNDEF(0x0), FLOAT(6.446998596191406), UNDEF(0x0), FLOAT(-565.281005859375), UNDEF(0x0), FLOAT(179.9320068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(-321.6019287109375), UNDEF(0x0), FLOAT(6.548999786376953), UNDEF(0x0), FLOAT(-564.5009765625), UNDEF(0x0), FLOAT(180.19696044921875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Bugbear... Heard you guys have fallen into a whole', UNDEF(0x0), INT(10), UNDEF(0x0), 'lot of debt recently.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'So you came all the way to Tharbad to try and turn', UNDEF(0x0), INT(10), UNDEF(0x0), 'your luck around, is that it? Gotta say, I admire you', UNDEF(0x0), INT(10), UNDEF(0x0), 'for going to all the effort.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.7689208984375), UNDEF(0x0), FLOAT(7.565999984741211), UNDEF(0x0), FLOAT(-575.601806640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.693998336791992), UNDEF(0x0), FLOAT(-133.7879638671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9119999408721924), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(-323.68701171875), UNDEF(0x0), FLOAT(6.608999252319336), UNDEF(0x0), FLOAT(-565.345947265625), UNDEF(0x0), FLOAT(176.41595458984375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "But that doesn't give you the right to steal OUR", UNDEF(0x0), INT(10), UNDEF(0x0), 'treasure.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'I mean, have you no dignity?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.47900390625), UNDEF(0x0), FLOAT(7.750999450683594), UNDEF(0x0), FLOAT(-565.516845703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.173999786376953), UNDEF(0x0), FLOAT(-76.14797973632812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0819997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Insult us all you want, but whoever gets that treasure', UNDEF(0x0), INT(10), UNDEF(0x0), 'in the end is the winner! No matter the means!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), "If you don't agree to our demands, we won't show you", UNDEF(0x0), INT(10), UNDEF(0x0), 'any mercy!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 219,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-321.032958984375), UNDEF(0x0), FLOAT(7.08799934387207), UNDEF(0x0), FLOAT(-574.16796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7859997749328613), UNDEF(0x0), FLOAT(-168.0679931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "I don't care what you say—WE found this treasure!", UNDEF(0x0), INT(10), UNDEF(0x0), "Which means it's OURS! And we're not handing", UNDEF(0x0), INT(10), UNDEF(0x0), 'it over!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'And if you try to take it by force, you better believe', UNDEF(0x0), INT(10), UNDEF(0x0), "we're gonna fight fire with fire!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.3369140625), UNDEF(0x0), FLOAT(7.732999801635742), UNDEF(0x0), FLOAT(-574.7939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.613998413085938), UNDEF(0x0), FLOAT(-169.38800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2899999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4489998817443848), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Besides, this treasure is Ahrens'—the thief who stood", UNDEF(0x0), INT(10), UNDEF(0x0), 'up for others when nobody else would...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "There's no way we'd hand it over to the likes of you!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "So to quote Arkride, 'Afraid we can't agree to that", UNDEF(0x0), INT(10), UNDEF(0x0), "request of yours. It just ain't up to our standards.'", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "Now let's give these small fry the punishment they", UNDEF(0x0), INT(10), UNDEF(0x0), 'deserve!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_04_00

    CallFunction("EVENT_BEGIN", [INT(7544)])
    CallFunction("camera_lookat", [FLOAT(-295.6448974609375), FLOAT(15.979000091552734), FLOAT(-559.544921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.376998901367188), FLOAT(-108.09597778320312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(39.03999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e47evt05', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62995), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62996), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20002), INT(0), INT(0)])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("CHR_ERASE", [INT(20002)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvSquatLoop', INT(0)])
    CallFunction("CHR_ERASE", [INT(62990)])
    CallFunction("CHR_ERASE", [INT(62991)])
    CallFunction("CHR_ERASE", [INT(62992)])
    CallFunction("CHR_ERASE", [INT(62993)])
    CallFunction("CHR_ERASE", [INT(62994)])
    CallFunction("CHR_ERASE", [INT(62995)])
    CallFunction("CHR_ERASE", [INT(62996)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-296.97998046875), FLOAT(7.739999771118164), FLOAT(-551.2578125), FLOAT(220.88995361328125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-296.698974609375), FLOAT(7.717998504638672), FLOAT(-551.927001953125), FLOAT(220.88995361328125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-295.2279052734375), FLOAT(7.756999969482422), FLOAT(-552.099853515625), FLOAT(220.88995361328125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-294.1519775390625), FLOAT(7.86199951171875), FLOAT(-553.6279296875), FLOAT(220.88995361328125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-294.5909423828125), FLOAT(7.834999084472656), FLOAT(-552.841796875), FLOAT(220.88995361328125)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-318.91796875), FLOAT(6.413999557495117), FLOAT(-539.39697265625), FLOAT(158.40399169921875)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-320.64599609375), FLOAT(6.413999557495117), FLOAT(-539.60595703125), FLOAT(158.40399169921875)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-319.2529296875), FLOAT(6.413999557495117), FLOAT(-538.718994140625), FLOAT(158.40399169921875)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-320.805908203125), FLOAT(6.413999557495117), FLOAT(-538.784912109375), FLOAT(158.40399169921875)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-319.8739013671875), FLOAT(6.413999557495117), FLOAT(-538.474853515625), FLOAT(158.40399169921875)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-319.75), FLOAT(6.413999557495117), FLOAT(-539.593994140625), FLOAT(158.40399169921875)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-318.8209228515625), FLOAT(8.616996765136719), FLOAT(-539.5048828125), FLOAT(222.07196044921875)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-320.8629150390625), FLOAT(4.508998870849609), FLOAT(-577.010009765625), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(33.832000732421875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(10.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', "<K>'Um anel tecido pela luz guia do sol'... Acho que encontramos,", INT(10), 'pessoal!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-296.0050048828125), FLOAT(8.941997528076172), FLOAT(-552.072021484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.542999267578125), FLOAT(83.26397705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.677999496459961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_4#B_0>', 'Oho! E aposto que o tesouro está bem no', INT(10), 'meio, também!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_4#B_0>', 'Beleza, eu vou checar primeiro!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_8#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(18), FLOAT(-319.0458984375), FLOAT(6.322999954223633), FLOAT(-574.846923828125), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_flag", [INT(40801), INT(16)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-320.8629150390625), FLOAT(6.427999496459961), FLOAT(-577.010009765625), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniWait', INT(0)])
    CallFunction("CHR_SHOW", [INT(62990)])
    CallFunction("CHR_SHOW", [INT(62991)])
    CallFunction("CHR_SHOW", [INT(62992)])
    CallFunction("CHR_SHOW", [INT(62993)])
    CallFunction("CHR_SHOW", [INT(62994)])
    CallFunction("CHR_SHOW", [INT(62995)])
    CallFunction("CHR_SHOW", [INT(62996)])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-319.8179931640625), FLOAT(6.3470001220703125), FLOAT(-575.94091796875), FLOAT(237.97296142578125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-320.6239013671875), FLOAT(6.3639984130859375), FLOAT(-575.705810546875), FLOAT(203.281982421875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-318.722900390625), FLOAT(6.256999969482422), FLOAT(-576.036865234375), FLOAT(249.82696533203125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-318.3070068359375), FLOAT(6.404998779296875), FLOAT(-576.954833984375), FLOAT(305.1119384765625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-319.365966796875), FLOAT(6.442998886108398), FLOAT(-576.798828125), FLOAT(245.7550048828125)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-319.3590087890625), FLOAT(8.53499984741211), FLOAT(-539.955810546875), FLOAT(226.449951171875)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-321.1090087890625), FLOAT(8.446998596191406), FLOAT(-540.577880859375), FLOAT(225.2550048828125)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-320.02197265625), FLOAT(8.608997344970703), FLOAT(-539.435791015625), FLOAT(217.11700439453125)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-321.1219482421875), FLOAT(8.484996795654297), FLOAT(-539.60888671875), FLOAT(211.20697021484375)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-320.656005859375), FLOAT(8.580997467041016), FLOAT(-539.157958984375), FLOAT(208.21197509765625)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-320.1639404296875), FLOAT(8.493999481201172), FLOAT(-540.161865234375), FLOAT(216.1009521484375)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-318.8209228515625), FLOAT(8.615997314453125), FLOAT(-539.5048828125), FLOAT(222.07196044921875)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-320.8209228515625), FLOAT(6.93699836730957), FLOAT(-576.796875), INT(0)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-320.8209228515625), FLOAT(6.93699836730957), FLOAT(-576.796875), INT(0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-320.8209228515625), FLOAT(6.93699836730957), FLOAT(-576.796875), INT(0)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-320.8209228515625), FLOAT(6.93699836730957), FLOAT(-576.796875), INT(0)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-320.8209228515625), FLOAT(6.93699836730957), FLOAT(-576.796875), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvSquatLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSquatLoop', INT(-1), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-320.7659912109375), FLOAT(6.814998626708984), FLOAT(-576.73193359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(36.24800109863281), FLOAT(-148.0379638671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8249998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(62990), INT(18), INT(0)])
    CallFunction("chr_look_chr", [INT(62991), INT(18), INT(0)])
    CallFunction("chr_look_chr", [INT(62992), INT(18), INT(0)])
    CallFunction("chr_look_chr", [INT(62993), INT(18), INT(0)])
    CallFunction("chr_look_chr", [INT(62994), INT(18), INT(0)])
    CallFunction("chr_look_chr", [INT(62995), INT(18), INT(0)])
    CallFunction("chr_look_chr", [INT(62996), INT(18), INT(0)])
    CallFunction("sound_play_se", [INT(41220), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.8499999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41220), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.8499999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41263), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.413999557495117), INT(10), INT(0), INT(-1)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvSquatEnd', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSquatEnd', INT(-1), FLOAT(1.0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-319.5369873046875), FLOAT(7.465999603271484), FLOAT(-576.178955078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.871997833251953), FLOAT(60.96199035644531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiRyote', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#L_0#G[2]#M_0#B_0>', 'Hah. Não achei que a gente ia encontrar alguma coisa de verdade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', 'Parece que estávamos certos em fazer essa aposta.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.3179931640625), FLOAT(7.529998779296875), FLOAT(-575.7978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.807999610900879), FLOAT(-33.79798889160156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3879995346069336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_0#B_0><K>', 'O que será que tem dentro?! Vamos lá, abre logo, Nadia!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiRyoteEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E[1]#M_0#B_0>', 'Claro, com certeza—pelo menos, é o que eu gostaria de dizer.', INT(10), 'Mas...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(62991), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(18), FLOAT(357.2119140625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-318.701904296875), FLOAT(6.254999160766602), FLOAT(-575.27001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.047998428344727), FLOAT(174.32196044921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(37.136993408203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-318.4139404296875), FLOAT(6.267999649047852), FLOAT(-575.242919921875), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(150.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0><K>', 'Sabemos que vocês estão aí, seus esquisitos. Então por que', INT(10), 'não saem logo de uma vez?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-319.6820068359375), FLOAT(7.684999465942383), FLOAT(-576.012939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.4720001220703125), FLOAT(131.001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.37399959564209), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(62991), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(62991), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(62991), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(62991), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(62991), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(0.343999981880188), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(353.0699462890625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(24), FLOAT(314.06494140625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(173), FLOAT(356.5399169921875), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', 'Todo esse sigilo que vocês estavam tentando manter não foi tão', INT(10), 'sutil quanto pensaram. Só pra constar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', 'A casa caiu. Melhor mostrarem as caras, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62991), '???'])
    Command("Cmd_text_06", [INT(62991), '<#E_2#M_2#B_0>', 'Tch. Acho que não temos muita escolha...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(62991), ''])
    CallFunction("sound_set_voice_volume", [INT(25), FLOAT(8.0), FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-320.751953125), FLOAT(6.57499885559082), FLOAT(-566.081787109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-323.7999267578125), FLOAT(6.765998840332031), FLOAT(-570.847900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-321.408935546875), FLOAT(7.4720001220703125), FLOAT(-565.7138671875), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-321.5489501953125), FLOAT(6.387998580932617), FLOAT(-574.6669921875), FLOAT(0.343999981880188)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-322.7449951171875), FLOAT(6.458000183105469), FLOAT(-575.156982421875), FLOAT(0.5929999351501465)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-320.06396484375), FLOAT(6.304998397827148), FLOAT(-574.36083984375), FLOAT(353.0699462890625)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-318.6339111328125), FLOAT(6.257999420166016), FLOAT(-575.10302734375), FLOAT(357.3299560546875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-320.7359619140625), FLOAT(6.366998672485352), FLOAT(-575.621826171875), FLOAT(358.9678955078125)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-321.1959228515625), FLOAT(6.571998596191406), FLOAT(-563.81591796875), FLOAT(172.97998046875)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-319.85400390625), FLOAT(6.663999557495117), FLOAT(-562.469970703125), FLOAT(172.97998046875)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-322.9329833984375), FLOAT(6.736000061035156), FLOAT(-561.536865234375), FLOAT(172.97998046875)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-320.887939453125), FLOAT(6.774999618530273), FLOAT(-560.9189453125), FLOAT(172.97998046875)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-323.469970703125), FLOAT(6.672998428344727), FLOAT(-563.185791015625), FLOAT(172.97998046875)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-318.8399658203125), FLOAT(6.592998504638672), FLOAT(-563.43896484375), FLOAT(172.97998046875)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-321.85693359375), FLOAT(6.677000045776367), FLOAT(-562.3408203125), FLOAT(175.5780029296875)])
    CallFunction("chr_move_to", [INT(62990), FLOAT(-320.9580078125), FLOAT(6.48699951171875), FLOAT(-565.7490234375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62991), FLOAT(-319.54296875), FLOAT(6.467998504638672), FLOAT(-564.989990234375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62992), FLOAT(-322.41796875), FLOAT(6.576999664306641), FLOAT(-565.720947265625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62993), FLOAT(-320.490966796875), FLOAT(6.525999069213867), FLOAT(-564.138916015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62994), FLOAT(-323.2069091796875), FLOAT(6.576000213623047), FLOAT(-565.31591796875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62995), FLOAT(-318.6129150390625), FLOAT(6.51099967956543), FLOAT(-565.281005859375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62996), FLOAT(-321.6019287109375), FLOAT(6.566999435424805), FLOAT(-564.5009765625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(62990), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62991), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62992), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62993), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62994), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62995), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62996), INT(0), FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(62991), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(62994), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(62995), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniWalk', INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_127"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62990), LoadResult(0)])

    Label("Loc_127")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_128"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62991), LoadResult(0)])

    Label("Loc_128")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_129"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62992), LoadResult(0)])

    Label("Loc_129")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_130"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62993), LoadResult(0)])

    Label("Loc_130")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_131"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62994), LoadResult(0)])

    Label("Loc_131")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_132"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62995), LoadResult(0)])

    Label("Loc_132")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_133"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62996), LoadResult(0)])

    Label("Loc_133")

    Command("SetAnimation", [INT(24), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(17), FLOAT(0.5999999046325684)])
    CallFunction("CHR_LOOK_RESET", [INT(23), FLOAT(0.5999999046325684)])
    CallFunction("CHR_LOOK_RESET", [INT(173), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(17), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(18), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(24), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(173), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(23), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(17), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(17), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(17), '<#E_0#M_0#B_0><K>', 'Esses caras não são...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(25), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-321.4359130859375), FLOAT(7.665998458862305), FLOAT(-575.1298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.293998718261719), FLOAT(94.85598754882812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.366999626159668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(5.0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-320.9580078125), FLOAT(6.483999252319336), FLOAT(-565.7490234375), FLOAT(176.40399169921875)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-319.54296875), FLOAT(6.487998962402344), FLOAT(-564.989990234375), FLOAT(176.39996337890625)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-322.41796875), FLOAT(6.547998428344727), FLOAT(-565.720947265625), FLOAT(176.40399169921875)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-320.490966796875), FLOAT(6.549999237060547), FLOAT(-564.138916015625), FLOAT(176.4169921875)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-323.2069091796875), FLOAT(6.593999862670898), FLOAT(-565.31591796875), FLOAT(176.41595458984375)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-318.6129150390625), FLOAT(6.465000152587891), FLOAT(-565.281005859375), FLOAT(176.4439697265625)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-321.6019287109375), FLOAT(6.548999786376953), FLOAT(-564.5009765625), FLOAT(176.708984375)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0><KR>', "Bugbear... Um grupo formado pelos chamados 'desertores", INT(10), "jaeger'."])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0><KR>', 'Suponho que ouvi dizer que eles acabaram vindo pra', INT(10), 'República recentemente.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiri', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E_A#M_0#B_0><K>', 'Então, o que exatamente vocês bichinhos-papões ou sei lá', INT(10), 'querem com a gente?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.251953125), FLOAT(7.796998977661133), FLOAT(-565.387939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.253997802734375), FLOAT(47.4119873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.219999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvKintyo', INT(-1), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(62991), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(62991), '<#E_0#M_6#B_0>', "É 'Bugbear' pra você, pirralha! Caramba, primeiro os fixers,", INT(10), 'agora vocês... Eu sei que vocês tão errando de', INT(10), 'propósito!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvTeukase', INT(-1), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(62990), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(62990), '<#E_0#M_2#B_0>', 'De qualquer forma, se não quiserem se machucar, vão nos dar', INT(10), 'esse tesouro aí, ouviram?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62990), '<#E_2#M_2#B_0>', 'Sem ressentimentos. Só precisamos da grana.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.97998046875), FLOAT(7.099998474121094), FLOAT(-566.120849609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.934000015258789), FLOAT(8.1719970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.70699691772461), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(17), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvKintyoEnd', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumiEnd', INT(-1), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_HIYAASE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0><K>', '(Muita ousadia da parte deles...)'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiriEnd'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0><KR>', '(Tenho a sensação de que não sabem bem com quem', INT(10), 'estão lidando...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.0360107421875), FLOAT(7.893999099731445), FLOAT(-574.302978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.694000244140625), FLOAT(137.2919921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.931999921798706), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvTeukaseEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(62990), INT(0)])
    CallFunction("chr_look_reset", [INT(62991), INT(0)])
    CallFunction("chr_look_reset", [INT(62992), INT(0)])
    CallFunction("chr_look_reset", [INT(62993), INT(0)])
    CallFunction("chr_look_reset", [INT(62994), INT(0)])
    CallFunction("chr_look_reset", [INT(62995), INT(0)])
    CallFunction("chr_look_reset", [INT(62996), INT(0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-320.9569091796875), FLOAT(6.493999481201172), FLOAT(-565.7529296875), FLOAT(179.8919677734375)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-319.7259521484375), FLOAT(6.451999664306641), FLOAT(-565.4169921875), FLOAT(179.88800048828125)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(-322.41796875), FLOAT(6.5579986572265625), FLOAT(-565.720947265625), FLOAT(179.8919677734375)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-320.490966796875), FLOAT(6.531999588012695), FLOAT(-564.138916015625), FLOAT(179.90496826171875)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-323.68701171875), FLOAT(6.612998962402344), FLOAT(-565.345947265625), FLOAT(179.90399169921875)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(-318.6129150390625), FLOAT(6.446998596191406), FLOAT(-565.281005859375), FLOAT(179.9320068359375)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(-321.6019287109375), FLOAT(6.548999786376953), FLOAT(-564.5009765625), FLOAT(180.19696044921875)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', 'Bugbear... Ouvi dizer que vocês se atolaram em', INT(10), 'dívidas recentemente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', 'Então vocês vieram até Tharbad pra tentar mudar', INT(10), 'a sorte de vocês, é isso? Tenho que dizer, admiro', INT(10), 'vocês por todo esse esforço.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.7689208984375), FLOAT(7.565999984741211), FLOAT(-575.601806640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.693998336791992), FLOAT(-133.7879638671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9119999408721924), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(-323.68701171875), FLOAT(6.608999252319336), FLOAT(-565.345947265625), FLOAT(176.41595458984375)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTekosiRyote', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', 'Mas isso não dá a vocês o direito de roubar o NOSSO', INT(10), 'tesouro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', 'Qual é, cadê a dignidade de vocês?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.47900390625), FLOAT(7.750999450683594), FLOAT(-565.516845703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.173999786376953), FLOAT(-76.14797973632812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0819997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62995), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_display_name", [INT(62990), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(62990), '<#E_2#M_2#B_0>', 'Insultem o quanto quiserem, mas quem pegar aquele tesouro', INT(10), 'no final é o vencedor! Não importam os meios!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62991), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(62991), '<#E_2#M_6#B_0>', 'Se não concordarem com nossas exigências, não teremos', INT(10), 'nenhuma piedade!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-321.032958984375), FLOAT(7.08799934387207), FLOAT(-574.16796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.7859997749328613), FLOAT(-168.0679931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(18), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_2#B_0><K>', 'Não ligo pro que vocês dizem—NÓS achamos este tesouro!', INT(10), 'O que significa que é NOSSO! E a gente não vai', INT(10), 'entregar!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_6#M_2#B_0><KR>', 'E se tentarem pegar à força, podem apostar que', INT(10), 'vamos combater fogo com fogo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.3369140625), FLOAT(7.732999801635742), FLOAT(-574.7939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.613998413085938), FLOAT(-169.38800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2899999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4489998817443848), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTekosiRyoteEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E[3]#M_2#B_0>', 'Além disso, este tesouro é do Ahrens—o ladrão que defendeu', INT(10), 'os outros quando ninguém mais o faria...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', 'Sem chance da gente entregar pra gente como vocês!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', "Então, citando Arkride: 'Receio que não podemos concordar com", INT(10), "esse seu pedido. Simplesmente não está nos nossos padrões.'"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', 'Agora vamos dar a essa ralé a punição que eles', INT(10), 'merecem!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x37513
    set_current_function("QSK302_04_00_END")
    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSK302_04_00', UNDEF(0x0), 'btl_QSK302_04_00', UNDEF(0x0)],
    )

#Instructions QSK302_04_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_QSK302_04_00', 'btl_QSK302_04_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x37543
    set_current_function("QSK302_04_01")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(7545), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-318.22900390625), UNDEF(0x0), FLOAT(7.052000045776367), UNDEF(0x0), FLOAT(-572.43798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.2899999618530273), UNDEF(0x0), FLOAT(-173.29400634765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.938999176025391), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evbom003', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0790_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0790_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0790_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0790', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0790', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr0790', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr0790', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e47evt05', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'vcar074', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'vcar074', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'etc0020_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0221', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0221', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0221', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32225', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32225', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32225', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32225', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8188), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8188), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv31140', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-319.8369140625), UNDEF(0x0), FLOAT(6.283998489379883), UNDEF(0x0), FLOAT(-572.559814453125), UNDEF(0x0), FLOAT(10.475997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-318.823974609375), UNDEF(0x0), FLOAT(6.23699951171875), UNDEF(0x0), FLOAT(-573.3740234375), UNDEF(0x0), FLOAT(9.254997253417969), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-317.6820068359375), UNDEF(0x0), FLOAT(6.177000045776367), UNDEF(0x0), FLOAT(-572.010009765625), UNDEF(0x0), FLOAT(6.025999069213867), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-316.0389404296875), UNDEF(0x0), FLOAT(6.093999862670898), UNDEF(0x0), FLOAT(-572.765869140625), UNDEF(0x0), FLOAT(355.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-317.0789794921875), UNDEF(0x0), FLOAT(6.149999618530273), UNDEF(0x0), FLOAT(-573.697021484375), UNDEF(0x0), FLOAT(5.937999725341797), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-318.39794921875), UNDEF(0x0), FLOAT(6.319999694824219), UNDEF(0x0), FLOAT(-567.510009765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-316.544921875), UNDEF(0x0), FLOAT(6.3899993896484375), UNDEF(0x0), FLOAT(-566.117919921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-319.1099853515625), UNDEF(0x0), FLOAT(6.409999847412109), UNDEF(0x0), FLOAT(-565.913818359375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-317.5859375), UNDEF(0x0), FLOAT(6.511999130249023), UNDEF(0x0), FLOAT(-564.434814453125), UNDEF(0x0), FLOAT(186.3709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-320.2269287109375), UNDEF(0x0), FLOAT(6.379999160766602), UNDEF(0x0), FLOAT(-568.10986328125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-316.8900146484375), UNDEF(0x0), FLOAT(6.274999618530273), UNDEF(0x0), FLOAT(-567.763916015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-315.3209228515625), UNDEF(0x0), FLOAT(6.3470001220703125), UNDEF(0x0), FLOAT(-566.876953125), UNDEF(0x0), FLOAT(192.64996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-325.846923828125), UNDEF(0x0), FLOAT(7.434999465942383), UNDEF(0x0), FLOAT(-542.60595703125), UNDEF(0x0), FLOAT(175.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-320.8629150390625), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-577.010009765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-120.7349853515625), UNDEF(0x0), FLOAT(8.80999755859375), UNDEF(0x0), FLOAT(-529.992919921875), UNDEF(0x0), FLOAT(260.199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-120.06097412109375), UNDEF(0x0), FLOAT(11.833000183105469), UNDEF(0x0), FLOAT(-514.14892578125), UNDEF(0x0), FLOAT(260.199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), '<K>Team Nana: 1, Bugbear: 0.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_N#M_0#B_0>', UNDEF(0x0), '<K>You said whoever gets the treasure in the end is the', UNDEF(0x0), INT(10), UNDEF(0x0), 'winner, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40306), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Your loss simply proves once and for all that you just', UNDEF(0x0), INT(10), UNDEF(0x0), "don't have what it takes to obtain such riches.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-320.3179931640625), UNDEF(0x0), FLOAT(7.040998458862305), UNDEF(0x0), FLOAT(-568.3837890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.729999542236328), UNDEF(0x0), FLOAT(-52.17399597167969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2029995918273926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40305), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Augh, can't believe we lost... But it's not too late! We", UNDEF(0x0), INT(10), UNDEF(0x0), 'prepared something special for the occasion!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-316.8289794921875), UNDEF(0x0), FLOAT(7.538999557495117), UNDEF(0x0), FLOAT(-572.848876953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.777000427246094), UNDEF(0x0), FLOAT(-111.20098876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.811999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41190), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(41190), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5216), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-162.3709716796875), UNDEF(0x0), FLOAT(14.211997985839844), UNDEF(0x0), FLOAT(-530.04296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1679997444152832), UNDEF(0x0), FLOAT(-103.84698486328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.12799072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(38.38899230957031), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-316.324951171875), UNDEF(0x0), FLOAT(6.424999237060547), UNDEF(0x0), FLOAT(-565.6337890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-224.64495849609375), UNDEF(0x0), FLOAT(10.997997283935547), UNDEF(0x0), FLOAT(-548.119873046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-228.323974609375), UNDEF(0x0), FLOAT(12.599998474121094), UNDEF(0x0), FLOAT(-533.033935546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-316.989990234375), UNDEF(0x0), FLOAT(7.719999313354492), UNDEF(0x0), FLOAT(-567.77001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.923999786376953), UNDEF(0x0), FLOAT(-44.8389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2219996452331543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlWait', UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvChr765_C01BtlWait', UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32226', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32226', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32226', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv32226', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40306), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Heh. Good thinkin', calling for backup.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40306), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Now we've REALLY got an advantage. Time to pay", UNDEF(0x0), INT(10), UNDEF(0x0), 'you back for making fools of us!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-317.9359130859375), UNDEF(0x0), FLOAT(7.677999496459961), UNDEF(0x0), FLOAT(-572.14697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.856998443603516), UNDEF(0x0), FLOAT(-155.0009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2039999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-192.48297119140625), UNDEF(0x0), FLOAT(11.98299789428711), UNDEF(0x0), FLOAT(-539.6669921875), UNDEF(0x0), FLOAT(265.658935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-191.3489990234375), UNDEF(0x0), FLOAT(13.687000274658203), UNDEF(0x0), FLOAT(-523.741943359375), UNDEF(0x0), FLOAT(265.659912109375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "They got a lot of guts, I'll give 'em that. And they're", UNDEF(0x0), INT(10), UNDEF(0x0), "more stubborn than I thought they'd be.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "Wish they'd use it for good or something.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(80), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "That's an awful lot of buggeroos... I mean, we can", UNDEF(0x0), INT(10), UNDEF(0x0), "definitely beat 'em, it's just...do we really have to?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-316.0989990234375), UNDEF(0x0), FLOAT(7.677999496459961), UNDEF(0x0), FLOAT(-572.706787109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.98299789428711), UNDEF(0x0), FLOAT(-146.16094970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.937999963760376), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(5), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Not to worry. It seems our reinforcements have', UNDEF(0x0), INT(10), UNDEF(0x0), 'arrived as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0><K>', UNDEF(0x0), 'Huh—', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-213.55596923828125), UNDEF(0x0), FLOAT(13.941997528076172), UNDEF(0x0), FLOAT(-525.89892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7369999885559082), UNDEF(0x0), FLOAT(112.35897827148438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.08899688720703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.933998107910156), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-253.72900390625), UNDEF(0x0), FLOAT(11.858997344970703), UNDEF(0x0), FLOAT(-539.6669921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-252.594970703125), UNDEF(0x0), FLOAT(13.562999725341797), UNDEF(0x0), FLOAT(-523.741943359375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-292.137939453125), UNDEF(0x0), FLOAT(8.05099868774414), UNDEF(0x0), FLOAT(-556.366943359375), UNDEF(0x0), FLOAT(230.64898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(-287.1649169921875), UNDEF(0x0), FLOAT(9.897998809814453), UNDEF(0x0), FLOAT(-546.449951171875), UNDEF(0x0), FLOAT(182.52294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(176.68096923828125), UNDEF(0x0), FLOAT(-6.153999328613281), UNDEF(0x0), FLOAT(-82.65499877929688), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-318.39794921875), UNDEF(0x0), FLOAT(6.330999374389648), UNDEF(0x0), FLOAT(-567.510009765625), UNDEF(0x0), FLOAT(61.730987548828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-316.324951171875), UNDEF(0x0), FLOAT(6.424999237060547), UNDEF(0x0), FLOAT(-565.6337890625), UNDEF(0x0), FLOAT(61.730987548828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-319.1099853515625), UNDEF(0x0), FLOAT(6.411998748779297), UNDEF(0x0), FLOAT(-565.913818359375), UNDEF(0x0), FLOAT(61.730987548828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-317.5859375), UNDEF(0x0), FLOAT(6.504999160766602), UNDEF(0x0), FLOAT(-564.434814453125), UNDEF(0x0), FLOAT(68.10198974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-320.2269287109375), UNDEF(0x0), FLOAT(6.379999160766602), UNDEF(0x0), FLOAT(-568.10986328125), UNDEF(0x0), FLOAT(61.730987548828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-316.8900146484375), UNDEF(0x0), FLOAT(6.268999099731445), UNDEF(0x0), FLOAT(-567.763916015625), UNDEF(0x0), FLOAT(61.730987548828125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-315.3209228515625), UNDEF(0x0), FLOAT(6.329999923706055), UNDEF(0x0), FLOAT(-566.876953125), UNDEF(0x0), FLOAT(74.3809814453125), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41362), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41362), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41108), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 223,
	nb_sth1 = 0x0,
	array2 = [INT(41191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41194), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-288.5), UNDEF(0x0), FLOAT(9.949996948242188), UNDEF(0x0), FLOAT(-550.7587890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-280.4459228515625), UNDEF(0x0), FLOAT(10.635997772216797), UNDEF(0x0), FLOAT(-545.389892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-289.1279296875), UNDEF(0x0), FLOAT(9.163997650146484), UNDEF(0x0), FLOAT(-549.673828125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.43199992179870605), UNDEF(0x0), FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(1.7289996147155762), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-317.39990234375), UNDEF(0x0), FLOAT(7.6829986572265625), UNDEF(0x0), FLOAT(-567.621826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(-101.864990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5939998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40306), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "Wha... What's the meaning of this?! A sniper...?!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Didn't actually think they'd have backup out here...", UNDEF(0x0), INT(10), UNDEF(0x0), "At this rate, we won't even have an advantage in", UNDEF(0x0), INT(10), UNDEF(0x0), 'numbers...!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40306), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-308.2979736328125), UNDEF(0x0), FLOAT(7.410999298095703), UNDEF(0x0), FLOAT(-560.122802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.645999908447266), UNDEF(0x0), FLOAT(27.547996520996094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.902999877929688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.414997100830078), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-317.5198974609375), UNDEF(0x0), FLOAT(6.345998764038086), UNDEF(0x0), FLOAT(-566.929931640625), UNDEF(0x0), FLOAT(36.407989501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-314.8380126953125), UNDEF(0x0), FLOAT(6.511999130249023), UNDEF(0x0), FLOAT(-563.996826171875), UNDEF(0x0), FLOAT(26.24199676513672), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-320.31298828125), UNDEF(0x0), FLOAT(6.583000183105469), UNDEF(0x0), FLOAT(-563.640869140625), UNDEF(0x0), FLOAT(39.572998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-317.6429443359375), UNDEF(0x0), FLOAT(6.642000198364258), UNDEF(0x0), FLOAT(-562.712890625), UNDEF(0x0), FLOAT(34.4119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-317.794921875), UNDEF(0x0), FLOAT(6.531000137329102), UNDEF(0x0), FLOAT(-564.298828125), UNDEF(0x0), FLOAT(42.27099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-315.448974609375), UNDEF(0x0), FLOAT(6.33799934387207), UNDEF(0x0), FLOAT(-566.972900390625), UNDEF(0x0), FLOAT(28.804000854492188), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-313.325927734375), UNDEF(0x0), FLOAT(6.323999404907227), UNDEF(0x0), FLOAT(-566.431884765625), UNDEF(0x0), FLOAT(26.67699432373047), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0221', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0221', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0221', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0220', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-266.2659912109375), UNDEF(0x0), FLOAT(13.161998748779297), UNDEF(0x0), FLOAT(-510.544921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-263.583984375), UNDEF(0x0), FLOAT(13.390998840332031), UNDEF(0x0), FLOAT(-507.6129150390625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-269.0589599609375), UNDEF(0x0), FLOAT(13.159000396728516), UNDEF(0x0), FLOAT(-507.2569580078125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-266.387939453125), UNDEF(0x0), FLOAT(13.347999572753906), UNDEF(0x0), FLOAT(-506.3280029296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-266.5408935546875), UNDEF(0x0), FLOAT(13.270999908447266), UNDEF(0x0), FLOAT(-507.9139404296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(-264.1939697265625), UNDEF(0x0), FLOAT(13.233997344970703), UNDEF(0x0), FLOAT(-510.5880126953125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(-262.0718994140625), UNDEF(0x0), FLOAT(13.334999084472656), UNDEF(0x0), FLOAT(-510.0469970703125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 209,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 198,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E_0#M_6#B_0>', UNDEF(0x0), 'R-RETREEEAT!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Jaeger Dropout', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_0#M_6#B_0>', UNDEF(0x0), "This just ain't worth it anymore!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 198,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 221,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-317.3309326171875), UNDEF(0x0), FLOAT(7.452999114990234), UNDEF(0x0), FLOAT(-573.079833984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.43499755859375), UNDEF(0x0), FLOAT(-110.45199584960938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5829992294311523), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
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
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0), FLOAT(-324.73291015625), UNDEF(0x0), FLOAT(7.555999755859375), UNDEF(0x0), FLOAT(-544.4208984375), UNDEF(0x0), FLOAT(175.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-322.720947265625), UNDEF(0x0), FLOAT(8.226997375488281), UNDEF(0x0), FLOAT(-538.98095703125), UNDEF(0x0), FLOAT(175.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Well. I see they're discerning enough to know when", UNDEF(0x0), INT(10), UNDEF(0x0), 'to make a strategic withdrawal, at least.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Ugh, they're running away so fast, too... We don't", UNDEF(0x0), INT(10), UNDEF(0x0), "gotta chase them, do we? I'm tired...", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-317.64990234375), UNDEF(0x0), FLOAT(7.762998580932617), UNDEF(0x0), FLOAT(-571.989990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.113998413085938), UNDEF(0x0), FLOAT(144.427978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8769998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(8188), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'Not exactly the first person I thought would come to', UNDEF(0x0), INT(10), UNDEF(0x0), 'our aid.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-324.48095703125), UNDEF(0x0), FLOAT(8.770999908447266), UNDEF(0x0), FLOAT(-544.468017578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-325.179931640625), UNDEF(0x0), FLOAT(8.532997131347656), UNDEF(0x0), FLOAT(-546.309814453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-324.659912109375), UNDEF(0x0), FLOAT(8.959999084472656), UNDEF(0x0), FLOAT(-544.408935546875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(45.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(8188), UNDEF(0x0), '#E_2#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Think it's about time you told us your secret. Don't", UNDEF(0x0), INT(10), UNDEF(0x0), 'you, Fatih?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_04_01

    CallFunction("EVENT_BEGIN", [INT(7545)])
    CallFunction("camera_lookat", [FLOAT(-318.22900390625), FLOAT(7.052000045776367), FLOAT(-572.43798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.2899999618530273), FLOAT(-173.29400634765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.938999176025391), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evbom003', INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(8188), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0790_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0790_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0790_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0790', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0790', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr0790', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr0790', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e47evt05', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'vcar074', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'vcar074', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'etc0020_c01', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8188), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40306), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("CHR_SETARM", [INT(17), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(18), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(23), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(24), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40301), INT(3), 'AniAttachEqu0221', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(3), 'AniAttachEqu0221', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40303), INT(3), 'AniAttachEqu0221', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40304), INT(3), 'AniAttachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40305), INT(3), 'AniAttachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40306), INT(3), 'AniAttachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40307), INT(3), 'AniAttachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvChr765_C01BtlDeadLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvChr765_C01BtlDeadLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvChr765_C01BtlDeadLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEv32225', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEv32225', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEv32225', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEv32225', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8188), INT(3), 'AniAttachEqu0236', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8188), INT(2), 'AniEv31140', INT(-1), FLOAT(1.0)])
    CallFunction("chr_set_stand_type", [INT(40802), INT(1), multiply(FLOAT(0.8629999160766602), INT(2)), multiply(FLOAT(1.3819999694824219), INT(2))])
    CallFunction("chr_set_stand_type", [INT(40803), INT(1), multiply(FLOAT(0.8629999160766602), INT(2)), multiply(FLOAT(1.3819999694824219), INT(2))])
    CallFunction("CHR_ERASE", [INT(8188)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-319.8369140625), FLOAT(6.283998489379883), FLOAT(-572.559814453125), FLOAT(10.475997924804688)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-318.823974609375), FLOAT(6.23699951171875), FLOAT(-573.3740234375), FLOAT(9.254997253417969)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-317.6820068359375), FLOAT(6.177000045776367), FLOAT(-572.010009765625), FLOAT(6.025999069213867)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-316.0389404296875), FLOAT(6.093999862670898), FLOAT(-572.765869140625), FLOAT(355.614990234375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-317.0789794921875), FLOAT(6.149999618530273), FLOAT(-573.697021484375), FLOAT(5.937999725341797)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-318.39794921875), FLOAT(6.319999694824219), FLOAT(-567.510009765625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-316.544921875), FLOAT(6.3899993896484375), FLOAT(-566.117919921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-319.1099853515625), FLOAT(6.409999847412109), FLOAT(-565.913818359375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-317.5859375), FLOAT(6.511999130249023), FLOAT(-564.434814453125), FLOAT(186.3709716796875)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-320.2269287109375), FLOAT(6.379999160766602), FLOAT(-568.10986328125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-316.8900146484375), FLOAT(6.274999618530273), FLOAT(-567.763916015625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-315.3209228515625), FLOAT(6.3470001220703125), FLOAT(-566.876953125), FLOAT(192.64996337890625)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(-325.846923828125), FLOAT(7.434999465942383), FLOAT(-542.60595703125), FLOAT(175.9749755859375)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-320.8629150390625), FLOAT(6.427999496459961), FLOAT(-577.010009765625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-120.7349853515625), FLOAT(8.80999755859375), FLOAT(-529.992919921875), FLOAT(260.199951171875)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-120.06097412109375), FLOAT(11.833000183105469), FLOAT(-514.14892578125), FLOAT(260.199951171875)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(40306), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(40306), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_0#B_0>', '<K>Time Nana: 1, Bugbear: 0.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_N#M_0#B_0>', '<K>Você disse que quem ficar com o tesouro no final é o', INT(10), 'vencedor, certo?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(40306), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', '<KR>Sua derrota simplesmente prova de uma vez por todas que você', INT(10), 'não tem o que é preciso para obter tais riquezas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-320.3179931640625), FLOAT(7.040998458862305), FLOAT(-568.3837890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.729999542236328), FLOAT(-52.17399597167969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2029995918273926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(40305), INT(80), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("chr_set_display_name", [INT(40305), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(40305), '<#E_0#M_2#B_0>', 'Argh, não acredito que perdemos... Mas não é tarde demais! Nós', INT(10), 'preparamos algo especial para a ocasião!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40305), ''])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-316.8289794921875), FLOAT(7.538999557495117), FLOAT(-572.848876953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.777000427246094), FLOAT(-111.20098876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.811999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("sound_play_se", [INT(41190), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(40802), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(40802), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(40802), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(40802), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(40802), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_stop_se", [INT(41190), INT(1)])
    CallFunction("sound_play_se", [INT(40503), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5216), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(-162.3709716796875), FLOAT(14.211997985839844), FLOAT(-530.04296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.1679997444152832), FLOAT(-103.84698486328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(34.12799072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(38.38899230957031), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(40301), INT(16)])
    CallFunction("chr_set_flag", [INT(40302), INT(16)])
    CallFunction("chr_set_flag", [INT(40303), INT(16)])
    CallFunction("chr_set_flag", [INT(40304), INT(16)])
    CallFunction("chr_set_flag", [INT(40305), INT(16)])
    CallFunction("chr_set_flag", [INT(40306), INT(16)])
    CallFunction("chr_set_flag", [INT(40307), INT(16)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-316.324951171875), FLOAT(6.424999237060547), FLOAT(-565.6337890625), FLOAT(180.0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvChr765_C01BtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvChr765_C01BtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvChr765_C01BtlWeak', INT(0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40802), FLOAT(-224.64495849609375), FLOAT(10.997997283935547), FLOAT(-548.119873046875), multiply(FLOAT(1.0), INT(15)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40803), FLOAT(-228.323974609375), FLOAT(12.599998474121094), FLOAT(-533.033935546875), multiply(FLOAT(1.0), INT(15)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40802), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40803), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunction("sound_stop_se", [INT(40503), FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-316.989990234375), FLOAT(7.719999313354492), FLOAT(-567.77001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.923999786376953), FLOAT(-44.8389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2219996452331543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(17), INT(40301), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(40301), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(40301), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(40306), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(40306), FLOAT(0.5)])
    CallFunction("chr_stop_move", [INT(40802), INT(0)])
    CallFunction("chr_stop_move", [INT(40803), INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvChr765_C01BtlWait', INT(1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvChr765_C01BtlWait', FLOAT(1.1999998092651367), FLOAT(1.0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvChr765_C01BtlWait', FLOAT(1.0999999046325684), FLOAT(1.0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEv32226', INT(-1), FLOAT(1.0999999046325684)])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEv32226', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEv32226', INT(-1), FLOAT(0.8999998569488525)])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEv32226', INT(-1), FLOAT(0.9499998092651367)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40301), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40302), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40303), INT(3), INT(0)])
    CallFunction("CHR_LOOK_RESET", [INT(40305), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(40306), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(40306), '<#E_0#M_A#B_0>', 'Heh. Bem pensado, chamar reforços.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40306), '<#E_0#M_2#B_0>', 'Agora nós REALMENTE temos vantagem. Hora de pagar', INT(10), 'na mesma moeda por nos fazerem de idiotas!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40306), ''])
    CallFunction("camera_lookat", [FLOAT(-317.9359130859375), FLOAT(7.677999496459961), FLOAT(-572.14697265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.856998443603516), FLOAT(-155.0009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2039999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-192.48297119140625), FLOAT(11.98299789428711), FLOAT(-539.6669921875), FLOAT(265.658935546875)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-191.3489990234375), FLOAT(13.687000274658203), FLOAT(-523.741943359375), FLOAT(265.659912109375)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', 'Eles têm muita coragem, tenho que admitir. E são', INT(10), 'mais teimosos do que pensei que seriam.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_0#B_0>', 'Queria que usassem isso pro bem ou algo assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(18), INT(0), INT(80), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', 'É um monte de malencarados... Quer dizer, a gente consegue', INT(10), 'vencer eles, certeza, mas... a gente precisa mesmo?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-316.0989990234375), FLOAT(7.677999496459961), FLOAT(-572.706787109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.98299789428711), FLOAT(-146.16094970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.937999963760376), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(24), INT(5), INT(-20), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', 'Não se preocupem. Parece que nossos reforços também', INT(10), 'chegaram.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(24), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(17), '<#L_0#G[2]#M_0#B_0><K>', 'Hã—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40500), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-213.55596923828125), FLOAT(13.941997528076172), FLOAT(-525.89892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.7369999885559082), FLOAT(112.35897827148438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.08899688720703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.933998107910156), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(10.0)])
    CallFunction("chr_move_to", [INT(40802), FLOAT(-253.72900390625), FLOAT(11.858997344970703), FLOAT(-539.6669921875), multiply(FLOAT(1.0), INT(15)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40803), FLOAT(-252.594970703125), FLOAT(13.562999725341797), FLOAT(-523.741943359375), multiply(FLOAT(1.0), INT(15)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40802), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40803), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_flag", [INT(40802), INT(8)])
    CallFunction("chr_set_flag", [INT(40803), INT(8)])
    CallFunction("chr_set_stand_type", [INT(40803), INT(0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(40802), INT(0)])
    CallFunction("chr_stop_move", [INT(40803), INT(0)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-292.137939453125), FLOAT(8.05099868774414), FLOAT(-556.366943359375), FLOAT(230.64898681640625)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(-287.1649169921875), FLOAT(9.897998809814453), FLOAT(-546.449951171875), FLOAT(182.52294921875)])
    CallFunction("chr_set_rot", [INT(40803), FLOAT(176.68096923828125), FLOAT(-6.153999328613281), FLOAT(-82.65499877929688)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-318.39794921875), FLOAT(6.330999374389648), FLOAT(-567.510009765625), FLOAT(61.730987548828125)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-316.324951171875), FLOAT(6.424999237060547), FLOAT(-565.6337890625), FLOAT(61.730987548828125)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-319.1099853515625), FLOAT(6.411998748779297), FLOAT(-565.913818359375), FLOAT(61.730987548828125)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-317.5859375), FLOAT(6.504999160766602), FLOAT(-564.434814453125), FLOAT(68.10198974609375)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-320.2269287109375), FLOAT(6.379999160766602), FLOAT(-568.10986328125), FLOAT(61.730987548828125)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-316.8900146484375), FLOAT(6.268999099731445), FLOAT(-567.763916015625), FLOAT(61.730987548828125)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-315.3209228515625), FLOAT(6.329999923706055), FLOAT(-566.876953125), FLOAT(74.3809814453125)])
    CallFunction("chr_look_reset", [INT(23), INT(0)])
    CallFunction("chr_look_reset", [INT(17), INT(0)])
    CallFunction("chr_look_reset", [INT(18), INT(0)])
    CallFunction("chr_look_reset", [INT(24), INT(0)])
    CallFunction("chr_look_reset", [INT(173), INT(0)])
    CallFunction("chr_look_reset", [INT(40301), INT(0)])
    CallFunction("chr_look_reset", [INT(40302), INT(0)])
    CallFunction("chr_look_reset", [INT(40303), INT(0)])
    CallFunction("chr_look_reset", [INT(40304), INT(0)])
    CallFunction("chr_look_reset", [INT(40305), INT(0)])
    CallFunction("chr_look_reset", [INT(40306), INT(0)])
    CallFunction("chr_look_reset", [INT(40307), INT(0)])
    CallFunction("chr_face", [INT(23), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40306), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(40307), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40301), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40302), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40303), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40304), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40305), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40306), INT(40803), INT(0)])
    CallFunction("chr_look_chr", [INT(40307), INT(40803), INT(0)])
    CallFunction("sound_play_se", [INT(41362), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41362), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_se", [INT(40500), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41108), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41191), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_se", [INT(41191), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41194), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-288.5), FLOAT(9.949996948242188), FLOAT(-550.7587890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-280.4459228515625), FLOAT(10.635997772216797), FLOAT(-545.389892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-289.1279296875), FLOAT(9.163997650146484), FLOAT(-549.673828125), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(40802), FLOAT(0.43199992179870605), FLOAT(1.0479998588562012), FLOAT(1.7289996147155762), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-317.39990234375), FLOAT(7.6829986572265625), FLOAT(-567.621826171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.284000396728516), FLOAT(-101.864990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5939998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(40301), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(40306), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(40305), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(40306), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(40306), '<#E_E#M_2#B_0>', 'O... O que significa isso?! Um atirador...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40306), ''])
    CallFunction("chr_set_display_name", [INT(40301), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(40301), '<#E_8#M_2#B_0>', 'Não achei que eles teriam reforços aqui fora mesmo...', INT(10), 'Nesse ritmo, não teremos nem vantagem em', INT(10), 'números...!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    CallFunction("chr_look_chr", [INT(40301), INT(40306), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40306), INT(40301), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.3999996185302734)])
    CallFunction("sound_set_voice_volume", [INT(25), FLOAT(6.0), FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-308.2979736328125), FLOAT(7.410999298095703), FLOAT(-560.122802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.645999908447266), FLOAT(27.547996520996094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.902999877929688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.414997100830078), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(40802), INT(16)])
    CallFunction("chr_set_flag", [INT(40803), INT(16)])
    CallFunction("chr_look_reset", [INT(40301), INT(0)])
    CallFunction("chr_look_reset", [INT(40306), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-317.5198974609375), FLOAT(6.345998764038086), FLOAT(-566.929931640625), FLOAT(36.407989501953125)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-314.8380126953125), FLOAT(6.511999130249023), FLOAT(-563.996826171875), FLOAT(26.24199676513672)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-320.31298828125), FLOAT(6.583000183105469), FLOAT(-563.640869140625), FLOAT(39.572998046875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-317.6429443359375), FLOAT(6.642000198364258), FLOAT(-562.712890625), FLOAT(34.4119873046875)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-317.794921875), FLOAT(6.531000137329102), FLOAT(-564.298828125), FLOAT(42.27099609375)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(-315.448974609375), FLOAT(6.33799934387207), FLOAT(-566.972900390625), FLOAT(28.804000854492188)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(-313.325927734375), FLOAT(6.323999404907227), FLOAT(-566.431884765625), FLOAT(26.67699432373047)])
    Command("SetAnimation", [INT(40301), INT(3), 'AniDetachEqu0221', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(3), 'AniDetachEqu0221', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40303), INT(3), 'AniDetachEqu0221', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40304), INT(3), 'AniDetachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40305), INT(3), 'AniDetachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40306), INT(3), 'AniDetachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40307), INT(3), 'AniDetachEqu0220', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40305), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40306), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40307), INT(2), 'AniWait', INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(23), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(40301), INT(0)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(-266.2659912109375), FLOAT(13.161998748779297), FLOAT(-510.544921875), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-263.583984375), FLOAT(13.390998840332031), FLOAT(-507.6129150390625), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(40303), FLOAT(-269.0589599609375), FLOAT(13.159000396728516), FLOAT(-507.2569580078125), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(40304), FLOAT(-266.387939453125), FLOAT(13.347999572753906), FLOAT(-506.3280029296875), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(40305), FLOAT(-266.5408935546875), FLOAT(13.270999908447266), FLOAT(-507.9139404296875), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(40306), FLOAT(-264.1939697265625), FLOAT(13.233997344970703), FLOAT(-510.5880126953125), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(40307), FLOAT(-262.0718994140625), FLOAT(13.334999084472656), FLOAT(-510.0469970703125), multiply(FLOAT(4.0), FLOAT(1.1999998092651367)), INT(3), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40301), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40302), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40303), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40304), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40305), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40306), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40307), INT(0), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_134"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40301), LoadResult(0)])

    Label("Loc_134")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_135"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40302), LoadResult(0)])

    Label("Loc_135")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_136"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40303), LoadResult(0)])

    Label("Loc_136")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_137"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40304), LoadResult(0)])

    Label("Loc_137")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_138"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40305), LoadResult(0)])

    Label("Loc_138")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_139"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40306), LoadResult(0)])

    Label("Loc_139")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_140"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40307), LoadResult(0)])

    Label("Loc_140")

    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(40301), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(40301), '<#E_0#M_6#B_0>', 'R-RETIRAAAR!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    CallFunction("chr_set_display_name", [INT(40302), 'Ex-Jaeger'])
    Command("Cmd_text_06", [INT(40302), '<#E_0#M_6#B_0>', 'Isso não vale mais a pena!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40302), ''])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("sound_set_voice_volume", [INT(25), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-317.3309326171875), FLOAT(7.452999114990234), FLOAT(-573.079833984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.43499755859375), FLOAT(-110.45199584960938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5829992294311523), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(3.0)])
    CallFunction("CHR_SHOW", [INT(8188)])
    CallFunction("CHR_SHOW", [INT(40601)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("CHR_ERASE", [INT(40303)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(40305)])
    CallFunction("CHR_ERASE", [INT(40306)])
    CallFunction("CHR_ERASE", [INT(40307)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_stop_move", [INT(40302), INT(0)])
    CallFunction("chr_stop_move", [INT(40303), INT(0)])
    CallFunction("chr_stop_move", [INT(40304), INT(0)])
    CallFunction("chr_stop_move", [INT(40305), INT(0)])
    CallFunction("chr_stop_move", [INT(40306), INT(0)])
    CallFunction("chr_set_pos", [INT(8188), FLOAT(-324.73291015625), FLOAT(7.555999755859375), FLOAT(-544.4208984375), FLOAT(175.9749755859375)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(-322.720947265625), FLOAT(8.226997375488281), FLOAT(-538.98095703125), FLOAT(175.9749755859375)])
    CallFunction("chr_look_chr", [INT(8188), INT(23), FLOAT(0.5)])
    CallFunction("chr_face", [INT(17), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_0#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm'])
    CallFunction("EMO_HIYAASE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_HIYAASE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E_8#M_0#B_0>', 'Bom. Vejo que eles têm discernimento suficiente para saber', INT(10), 'quando fazer uma retirada estratégica, pelo menos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0>', 'Ugh, eles estão fugindo tão rápido também... A gente não', INT(10), 'precisa perseguir eles, né? Tô cansada...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-317.64990234375), FLOAT(7.762998580932617), FLOAT(-571.989990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.113998413085938), FLOAT(144.427978515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8769998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(23), INT(8188), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', 'Não é exatamente a primeira pessoa que pensei que viria', INT(10), 'nos ajudar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-324.48095703125), FLOAT(8.770999908447266), FLOAT(-544.468017578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-325.179931640625), FLOAT(8.532997131347656), FLOAT(-546.309814453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-324.659912109375), FLOAT(8.959999084472656), FLOAT(-544.408935546875), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(45.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(8188), '#E_2#M_4#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0><K>', 'Acho que já está na hora de você nos contar seu segredo. Não', INT(10), 'acha, Fatih?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [FLOAT(1.5)])
    CallFunction("fade_out", [FLOAT(2.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b56b
    set_current_function("QSK302_04_01_END")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSK302_04_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b5bc
    set_current_function("CN_31_02_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3449), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(550.051025390625), UNDEF(0x0), FLOAT(4.250999450683594), UNDEF(0x0), FLOAT(-581.532958984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.254997253417969), UNDEF(0x0), FLOAT(32.894989013671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.552997589111328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(549.375), UNDEF(0x0), FLOAT(3.2509994506835938), UNDEF(0x0), FLOAT(-582.001953125), UNDEF(0x0), FLOAT(81.52899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(550.7978515625), UNDEF(0x0), FLOAT(3.2059993743896484), UNDEF(0x0), FLOAT(-581.788818359375), UNDEF(0x0), FLOAT(261.7469482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Kevin's group decided to take a short break.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Everyone split up so they could spend their free time', UNDEF(0x0), INT(10), UNDEF(0x0), 'as they pleased.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(550.051025390625), UNDEF(0x0), FLOAT(4.250999450683594), UNDEF(0x0), FLOAT(-581.532958984375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.58599853515625), UNDEF(0x0), FLOAT(24.763999938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.444999694824219), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(308), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<K>Huh? You want me, the Heretic Hunter, to coach', UNDEF(0x0), INT(10), UNDEF(0x0), 'you on how to use concealed weapons?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(550.46484375), UNDEF(0x0), FLOAT(4.709999084472656), UNDEF(0x0), FLOAT(-581.94384765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.759998321533203), UNDEF(0x0), FLOAT(-76.47598266601562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2709999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Eeexactly! I mean, sure, you're the Heretic Hunter", UNDEF(0x0), INT(10), UNDEF(0x0), 'again NOW...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), 'But when you think about it, you made a decision to', UNDEF(0x0), INT(10), UNDEF(0x0), 'put that life away, just like us.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(549.5830078125), UNDEF(0x0), FLOAT(4.674999237060547), UNDEF(0x0), FLOAT(-582.14794921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.979999542236328), UNDEF(0x0), FLOAT(61.14698791503906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0049996376037598), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), "I guess so... You could say I'm sort of the trendsetter.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<KR>Now you get it! I figured maybe you could teach me a', UNDEF(0x0), INT(10), UNDEF(0x0), 'thing or two about non-lethal application of', UNDEF(0x0), INT(10), UNDEF(0x0), 'concealed weapons.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Well... I'd be lying if I said I didn't want to see some", UNDEF(0x0), INT(10), UNDEF(0x0), 'of your Garden techniques, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'All right, fine. I can run you through the basics.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_31_02_00

    CallFunction("EVENT_BEGIN", [INT(3449)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("camera_lookat", [FLOAT(550.051025390625), FLOAT(4.250999450683594), FLOAT(-581.532958984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.254997253417969), FLOAT(32.894989013671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.552997589111328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(549.375), FLOAT(3.2509994506835938), FLOAT(-582.001953125), FLOAT(81.52899169921875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(550.7978515625), FLOAT(3.2059993743896484), FLOAT(-581.788818359375), FLOAT(261.7469482421875)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(65535), '<C1>O grupo do Kevin decidiu fazer uma pequena pausa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Todos se separaram para aproveitar o tempo livre', INT(10), 'como quisessem.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvSianLoop'])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.0)])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_4#M_2#B_0'])
    CallFunction("camera_lookat", [FLOAT(550.051025390625), FLOAT(4.250999450683594), FLOAT(-581.532958984375), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.58599853515625), FLOAT(24.763999938964844), FLOAT(-0.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.444999694824219), FLOAT(3.0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvTeburiRyote'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("SOUND_PLAY_BGM", [INT(308), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_E#M_2#B_0>', '<K>Hã? Você quer que eu, o Caçador de Hereges, te ensine', INT(10), 'a usar armas ocultas?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(550.46484375), FLOAT(4.709999084472656), FLOAT(-581.94384765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.759998321533203), FLOAT(-76.47598266601562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2709999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(2), INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(18), '<#E[1]#M_2#B_0>', 'Eeexatamente! Quer dizer, claro, você é o Caçador de Hereges', INT(10), 'de novo AGORA...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_4#M_0#B_0>', 'Mas se parar pra pensar, você decidiu deixar', INT(10), 'essa vida de lado, assim como nós.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(549.5830078125), FLOAT(4.674999237060547), FLOAT(-582.14794921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.979999542236328), FLOAT(61.14698791503906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0049996376037598), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_2#B[3]>', 'Acho que sim... Dá pra dizer que sou meio que um pioneiro.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(18), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0>', '<KR>Agora você entendeu! Imaginei que talvez pudesse me ensinar', INT(10), 'uma coisa ou outra sobre o uso não letal de', INT(10), 'armas ocultas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', 'Bem... Eu estaria mentindo se dissesse que não quero ver algumas', INT(10), 'das suas técnicas do Jardim também.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvSianEnd'])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', 'Tudo bem, beleza. Posso te passar o básico.'])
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
#original file addr: 0x3bded
    set_current_function("CN_31_02_00_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_31_02_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3be11
    set_current_function("CN_31_02_01")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3450), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(578.597900390625), UNDEF(0x0), FLOAT(4.505998611450195), UNDEF(0x0), FLOAT(-553.413818359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4270000457763672), UNDEF(0x0), FLOAT(-41.29499816894531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.967998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(578.501953125), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-553.83984375), UNDEF(0x0), FLOAT(24.995994567871094), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(579.031982421875), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-552.706787109375), UNDEF(0x0), FLOAT(199.5), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(578.77294921875), UNDEF(0x0), FLOAT(4.505998611450195), UNDEF(0x0), FLOAT(-553.267822265625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2423), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>To start with, where do you hide those needles', UNDEF(0x0), INT(10), UNDEF(0x0), 'of yours?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(579.0029296875), UNDEF(0x0), FLOAT(4.9720001220703125), UNDEF(0x0), FLOAT(-553.0068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.065998077392578), UNDEF(0x0), FLOAT(-129.02496337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9110000133514404), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Umm, usually in my sleeves. That way when I need to', UNDEF(0x0), INT(10), UNDEF(0x0), 'use them, I can just slip them right out.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), 'And if I need to be extra stealthy, I hide them inside', UNDEF(0x0), INT(10), UNDEF(0x0), 'of Baron Bear.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(578.781005859375), UNDEF(0x0), FLOAT(4.831998825073242), UNDEF(0x0), FLOAT(-553.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.968999862670898), UNDEF(0x0), FLOAT(7.615999221801758), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2019996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Got'cha. You've got the right idea, but remember,", UNDEF(0x0), INT(10), UNDEF(0x0), 'metal detectors are pretty common these days.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'And there are people who will inspect your bear the', UNDEF(0x0), INT(10), UNDEF(0x0), "second they see it. It's the perfect place to hide stuff,", UNDEF(0x0), INT(10), UNDEF(0x0), 'after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "That's why I do this.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasi', UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(10552), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(578.9169921875), UNDEF(0x0), FLOAT(4.911998748779297), UNDEF(0x0), FLOAT(-552.660888671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.659999847412109), UNDEF(0x0), FLOAT(-19.433998107910156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2049999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0262', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv35510', UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_4#M_2#B_0>', UNDEF(0x0), "<KR>Wait... Where'd that come from?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), "I hide it in my belt. It's an ultra-thin dagger made of", UNDEF(0x0), INT(10), UNDEF(0x0), 'a special metal.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B[6]>', UNDEF(0x0), 'You could say I was inspired by the urumi—a', UNDEF(0x0), INT(10), UNDEF(0x0), 'whip-like sword from the South East.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Since it's thin and flexible, I can hide it in the leather", UNDEF(0x0), INT(10), UNDEF(0x0), 'of my belt without poking myself.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "But that doesn't mean it isn't sharp.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), 'Plus, if someone catches it with a metal detector,', UNDEF(0x0), INT(10), UNDEF(0x0), "they'll just think that it's part of the belt.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(578.94287109375), UNDEF(0x0), FLOAT(4.911998748779297), UNDEF(0x0), FLOAT(-553.093994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.04399871826172), UNDEF(0x0), FLOAT(-131.02099609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Wow... I didn't see that coming.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'I figured you just hid your weapons in your shoes or', UNDEF(0x0), INT(10), UNDEF(0x0), 'something.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_31_02_01

    CallFunction("EVENT_BEGIN", [INT(3450)])
    CallFunction("camera_lookat", [FLOAT(578.597900390625), FLOAT(4.505998611450195), FLOAT(-553.413818359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.4270000457763672), FLOAT(-41.29499816894531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.967998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(578.501953125), FLOAT(3.4319992065429688), FLOAT(-553.83984375), FLOAT(24.995994567871094)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(579.031982421875), FLOAT(3.4319992065429688), FLOAT(-552.706787109375), FLOAT(199.5)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.0)])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("camera_lookat", [FLOAT(578.77294921875), FLOAT(4.505998611450195), FLOAT(-553.267822265625), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(2), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("SOUND_PLAY_BGM", [INT(2423), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', '<K>Para começar, onde você esconde essas suas', INT(10), 'agulhas?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(579.0029296875), FLOAT(4.9720001220703125), FLOAT(-553.0068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.065998077392578), FLOAT(-129.02496337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9110000133514404), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(18), '<#E[1]#M_0#B_0>', 'Hmm, geralmente nas minhas mangas. Assim, quando preciso', INT(10), 'usar, posso simplesmente deslizá-las para fora.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_4#M_0#B_0>', 'E se preciso ser super furtiva, eu escondo elas dentro', INT(10), 'do Barão Urso.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(578.781005859375), FLOAT(4.831998825073242), FLOAT(-553.44580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.968999862670898), FLOAT(7.615999221801758), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2019996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', 'Saquei. Você tem a ideia certa, mas lembre-se,', INT(10), 'detectores de metal são bem comuns hoje em dia.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', 'E tem gente que vai revistar seu urso no', INT(10), 'segundo em que o virem. É o lugar perfeito pra esconder coisas,', INT(10), 'afinal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', 'É por isso que eu faço isso.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvToridasi'])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(10552), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(578.9169921875), FLOAT(4.911998748779297), FLOAT(-552.660888671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.659999847412109), FLOAT(-19.433998107910156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2049999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachEqu0262'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEv35510'])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(18), '<#E_4#M_2#B_0>', '<KR>Espera... De onde isso veio?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_4#M_0#B_0>', 'Eu escondo no meu cinto. É uma adaga ultrafina feita de', INT(10), 'um metal especial.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B[6]>', 'Pode-se dizer que me inspirei no urumi—uma', INT(10), 'espada tipo chicote do Sudeste.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', 'Como é fina e flexível, posso escondê-la no couro', INT(10), 'do meu cinto sem me furar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', 'Mas isso não significa que não seja afiada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_4#B_0>', 'Além disso, se alguém pegar no detector de metais,', INT(10), 'vão achar que é só parte do cinto.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(578.94287109375), FLOAT(4.911998748779297), FLOAT(-553.093994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.04399871826172), FLOAT(-131.02099609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.25), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSianEnd'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0>', 'Uau... Não esperava por essa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_0#B_0>', 'Achei que você só escondia suas armas nos sapatos ou', INT(10), 'algo assim.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c92a
    set_current_function("CN_31_02_01_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_31_02_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c94e
    set_current_function("CN_31_02_02")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(3451), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(564.837890625), UNDEF(0x0), FLOAT(4.505998611450195), UNDEF(0x0), FLOAT(-547.86181640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.572998046875), UNDEF(0x0), FLOAT(114.44598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.797998428344727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(564.430908203125), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-550.762939453125), UNDEF(0x0), FLOAT(24.995994567871094), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(567.533935546875), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-545.43701171875), UNDEF(0x0), FLOAT(199.5), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>Now, let's see what you'd do if you were passing your", UNDEF(0x0), INT(10), UNDEF(0x0), 'target on the street.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<K>Okay! I'm a pro at that!", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(567.350830078125), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-545.7978515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(564.0478515625), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-555.281982421875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(565.296875), UNDEF(0x0), FLOAT(4.505998611450195), UNDEF(0x0), FLOAT(-547.786865234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.18599998950958252), UNDEF(0x0), FLOAT(116.96197509765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.252998352050781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.108999252319336), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(566.10986328125), UNDEF(0x0), FLOAT(4.736000061035156), UNDEF(0x0), FLOAT(-548.0830078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.435997009277344), UNDEF(0x0), FLOAT(-155.90997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2319998741149902), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(566.302978515625), UNDEF(0x0), FLOAT(4.736000061035156), UNDEF(0x0), FLOAT(-548.1728515625), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[A]#M_0#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(10501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41159), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41038), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41040), UNDEF(0x0)],
    )

    add_struct(
	id = 220,
	nb_sth1 = 0x0,
	array2 = [INT(41422), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(566.663818359375), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-546.9638671875), UNDEF(0x0), FLOAT(30.475997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(567.469970703125), UNDEF(0x0), FLOAT(3.4319992065429688), UNDEF(0x0), FLOAT(-547.281005859375), UNDEF(0x0), FLOAT(341.77197265625), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Hah. Exactly what I expected.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(566.934814453125), UNDEF(0x0), FLOAT(3.6579999923706055), UNDEF(0x0), FLOAT(-546.2109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(567.1279296875), UNDEF(0x0), FLOAT(3.660999298095703), UNDEF(0x0), FLOAT(-544.77001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(567.14599609375), UNDEF(0x0), FLOAT(4.211999893188477), UNDEF(0x0), FLOAT(-546.22802734375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(567.242919921875), UNDEF(0x0), FLOAT(4.685998916625977), UNDEF(0x0), FLOAT(-546.89599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.144989013671875), UNDEF(0x0), FLOAT(-67.53900146484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4049997329711914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), "<KR>That'd get a normal person just fine.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>But you have to get into their range to do it. Which', UNDEF(0x0), INT(10), UNDEF(0x0), "means if the other person is faster than you, this'll", UNDEF(0x0), INT(10), UNDEF(0x0), 'happen.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(566.87890625), UNDEF(0x0), FLOAT(4.800998687744141), UNDEF(0x0), FLOAT(-546.85791015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.954999923706055), UNDEF(0x0), FLOAT(147.20599365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1669998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K>You're right... I didn't think about that. I guess I've", UNDEF(0x0), INT(10), UNDEF(0x0), 'never used this sort of technique on someone skilled.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Then, should I wait until I've gone past them, and", UNDEF(0x0), INT(10), UNDEF(0x0), 'then throw a needle behind me?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>They're pretty heavy, so they're quite powerful. And if", UNDEF(0x0), INT(10), UNDEF(0x0), "I put some poison on them, then they'd be more than", UNDEF(0x0), INT(10), UNDEF(0x0), 'enough to take someone down!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[A]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "Er—we're still talking about non-lethal techniques,", UNDEF(0x0), INT(10), UNDEF(0x0), 'right?', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Either way, it wouldn't work. Someone skilled would", UNDEF(0x0), INT(10), UNDEF(0x0), 'sense your bloodlust and dodge immediately.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Here's an idea... You use thread, right, Nadia?", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(567.1328125), UNDEF(0x0), FLOAT(4.870998382568359), UNDEF(0x0), FLOAT(-547.033935546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.15599822998047), UNDEF(0x0), FLOAT(-95.62298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(89.0679931640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yup! To seal my opponent's movement.", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Then maybe you could attach your thread to your', UNDEF(0x0), INT(10), UNDEF(0x0), 'needles before you throw them.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Or you could set up a bunch of thread ahead of time,', UNDEF(0x0), INT(10), UNDEF(0x0), 'and aim to graze them with your weapons.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>You'd be able to adjust your needles' trajectory in", UNDEF(0x0), INT(10), UNDEF(0x0), 'mid-air, and even a skilled opponent would have', UNDEF(0x0), INT(10), UNDEF(0x0), 'trouble keeping track of their movement.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), "Oh, wow! A mix of techniques, huh? I'm into that", UNDEF(0x0), INT(10), UNDEF(0x0), 'kind of thing!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'I met a maid in Crossbell with a similar style of', UNDEF(0x0), INT(10), UNDEF(0x0), 'fighting... I think I could maybe pull it off.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "It won't be easy, but if I can use both needles and", UNDEF(0x0), INT(10), UNDEF(0x0), 'thread simultaneously, the effort will be worth it!', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 222,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>And so the pair continued their special training...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Kevin revealed several methods of concealing', UNDEF(0x0), INT(10), UNDEF(0x0), 'weapons to Nadia...', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>And he was also able to use several of Nadia's", UNDEF(0x0), INT(10), UNDEF(0x0), 'techniques as a point of reference for himself.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 199,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_31_02_02

    CallFunction("EVENT_BEGIN", [INT(3451)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(564.837890625), FLOAT(4.505998611450195), FLOAT(-547.86181640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.572998046875), FLOAT(114.44598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.797998428344727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(564.430908203125), FLOAT(3.4319992065429688), FLOAT(-550.762939453125), FLOAT(24.995994567871094)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(567.533935546875), FLOAT(3.4319992065429688), FLOAT(-545.43701171875), FLOAT(199.5)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<KR>Agora, vejamos o que você faria se estivesse passando pelo seu', INT(10), 'alvo na rua.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0>', '<K>Ok! Sou profissional nisso!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(18), FLOAT(567.350830078125), FLOAT(3.4319992065429688), FLOAT(-545.7978515625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(23), FLOAT(564.0478515625), FLOAT(3.4319992065429688), FLOAT(-555.281982421875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(565.296875), FLOAT(4.505998611450195), FLOAT(-547.786865234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.18599998950958252), FLOAT(116.96197509765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.252998352050781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.108999252319336), INT(2), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(18), '#E[1]#M_0#B_0'])
    CallFunction("DOF_ON", [INT(2), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(566.10986328125), FLOAT(4.736000061035156), FLOAT(-548.0830078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.435997009277344), FLOAT(-155.90997314453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2319998741149902), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(566.302978515625), FLOAT(4.736000061035156), FLOAT(-548.1728515625), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(18), '#E[A]#M_0#B[3]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(10501), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41159), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(41038), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41040), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41422), FLOAT(-4.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(566.663818359375), FLOAT(3.4319992065429688), FLOAT(-546.9638671875), FLOAT(30.475997924804688)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(567.469970703125), FLOAT(3.4319992065429688), FLOAT(-547.281005859375), FLOAT(341.77197265625)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_face", [INT(18), '#E[9]#M_2#B_0'])
    CallFunction("CHR_SETARM", [INT(18), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBtlDeadLoop', INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', '<KR>Hah. Exatamente o que eu esperava.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(566.934814453125), FLOAT(3.6579999923706055), FLOAT(-546.2109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(567.1279296875), FLOAT(3.660999298095703), FLOAT(-544.77001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(567.14599609375), FLOAT(4.211999893188477), FLOAT(-546.22802734375), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(567.242919921875), FLOAT(4.685998916625977), FLOAT(-546.89599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(41.144989013671875), FLOAT(-67.53900146484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4049997329711914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B[7]>', '<KR>Isso pegaria uma pessoa normal tranquilamente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<KR>Mas você tem que entrar no alcance dela pra fazer isso. O que', INT(10), 'significa que se a outra pessoa for mais rápida, isso aqui', INT(10), 'acontece.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(566.87890625), FLOAT(4.800998687744141), FLOAT(-546.85791015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.954999923706055), FLOAT(147.20599365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1669998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniDetachWeapon', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSquatEnd', INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_2#B_0>', '<K>Você tem razão... Não pensei nisso. Acho que nunca', INT(10), 'usei esse tipo de técnica em alguém habilidoso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', '<K>Então, devo esperar até passar por eles e,', INT(10), 'daí, jogar uma agulha pra trás?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[1]#M_0#B_0>', '<K>Elas são bem pesadas, então são bem potentes. E se', INT(10), 'eu colocar veneno nelas, seriam mais do que', INT(10), 'suficientes pra derrubar alguém!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[A]#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_2#B_0>', 'Er—ainda estamos falando de técnicas não letais,', INT(10), 'né?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiRyote', INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', 'De qualquer forma, não funcionaria. Alguém habilidoso', INT(10), 'sentiria sua sede de sangue e desviaria na hora.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', 'Tenho uma ideia... Você usa linhas, certo, Nadia?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(567.1328125), FLOAT(4.870998382568359), FLOAT(-547.033935546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.15599822998047), FLOAT(-95.62298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_turn_to", [INT(18), FLOAT(89.0679931640625), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', 'Sim! Para selar o movimento do meu oponente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', '<KR>Então talvez você pudesse prender sua linha nas suas', INT(10), 'agulhas antes de jogá-las.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<KR>Ou você poderia preparar um monte de linhas com antecedência', INT(10), 'e mirar para acertá-los de raspão com suas armas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', '<KR>Você conseguiria ajustar a trajetória das agulhas no', INT(10), 'ar, e até um oponente habilidoso teria', INT(10), 'dificuldade em acompanhar o movimento.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSian', INT(-1)])
    Command("Cmd_text_06", [INT(18), '<#E_E#M_2#B_0>', 'Oh, uau! Uma mistura de técnicas, hein? Eu curto esse', INT(10), 'tipo de coisa!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[1]#M_0#B_0>', 'Conheci uma empregada em Crossbell com um estilo de', INT(10), 'luta parecido... Acho que talvez eu consiga fazer isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0>', 'Não vai ser fácil, mas se eu puder usar agulhas e', INT(10), 'linhas simultaneamente, o esforço vai valer a pena!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>E assim a dupla continuou seu treinamento especial...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Kevin revelou vários métodos de ocultação de', INT(10), 'armas para Nadia...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>E ele também conseguiu usar várias das técnicas', INT(10), 'de Nadia como ponto de referência para si mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3db57
    set_current_function("CN_31_02_02_END")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_31_02_02_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3dba8
    set_current_function("SB_02B_04_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(2624), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Kevin and crew picked up the rental car that Rufus', UNDEF(0x0), INT(10), UNDEF(0x0), 'had arranged for in advance and headed out to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Sandsea.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02B_04_00

    CallFunction("EVENT_BEGIN", [INT(2624)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Kevin e o grupo pegaram o carro alugado que Rufus', INT(10), 'havia arranjado com antecedência e foram para o', INT(10), 'Mar de Areia.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3dd88
    set_current_function("SB_02B_04_00_END")
    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02B_04_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3ddcd
    set_current_function("YR_CH_BTL_01_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(6152), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-481.0589599609375), UNDEF(0x0), FLOAT(5.414999008178711), UNDEF(0x0), FLOAT(37.77699279785156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.295999526977539), UNDEF(0x0), FLOAT(-63.35899353027344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7029995918273926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-480.6419677734375), UNDEF(0x0), FLOAT(3.8929996490478516), UNDEF(0x0), FLOAT(37.25999450683594), UNDEF(0x0), FLOAT(315.0399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A gigantic monster is roaming the area.', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions YR_CH_BTL_01_00

    CallFunction("EVENT_BEGIN", [INT(6152)])
    CallFunction("camera_lookat", [FLOAT(-481.0589599609375), FLOAT(5.414999008178711), FLOAT(37.77699279785156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.295999526977539), FLOAT(-63.35899353027344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7029995918273926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(65533), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65533), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-480.6419677734375), FLOAT(3.8929996490478516), FLOAT(37.25999450683594), FLOAT(315.0399169921875)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Um monstro gigantesco está vagando pela área.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("YR_CH_BTL_01_00_SELECT_00", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e055
    set_current_function("YR_CH_BTL_01_00_END")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.389999389648438), UNDEF(0x0), FLOAT(-49.63600158691406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_YR_CH_BTL_01_00', UNDEF(0x0), 'btl_YR_CH_BTL_01_00', UNDEF(0x0), INT(128), UNDEF(0x0), INT(6153), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-472.2689208984375), UNDEF(0x0), FLOAT(5.2239990234375), UNDEF(0x0), FLOAT(28.665000915527344), UNDEF(0x0), FLOAT(327.3800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(-471.0408935546875), UNDEF(0x0), FLOAT(4.541999816894531), UNDEF(0x0), FLOAT(36.569000244140625), UNDEF(0x0), FLOAT(349.0389404296875), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions YR_CH_BTL_01_00_END

    CallFunction("YR_CH_BTL_01_00_SELECT_00", [])
    CallFunction("camera_rotate", [FLOAT(16.389999389648438), FLOAT(-49.63600158691406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_75", equal(LoadResult(0), INT(0)))
    CallFunction("EVENT_END_BTL", ['BT_AREA_YR_CH_BTL_01_00', 'btl_YR_CH_BTL_01_00', INT(128), INT(6153)])
    JUMP('Loc_76')

    Label("Loc_75")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-472.2689208984375), FLOAT(5.2239990234375), FLOAT(28.665000915527344), FLOAT(327.3800048828125)])
    CallFunction("game_set_vehicle_arrange_pos", [INT(20002), FLOAT(-471.0408935546875), FLOAT(4.541999816894531), FLOAT(36.569000244140625), FLOAT(349.0389404296875)])
    CallFunction("EVENT_END", [])

    Label("Loc_76")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e158
    set_current_function("YR_CH_BTL_01_00_SELECT_00")
    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Challenge', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 196,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 197,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 195,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 194,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Challenge', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 192,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 196,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 197,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 193,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 195,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 218,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions YR_CH_BTL_01_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_77", equal(LoadResult(0), INT(-1)))
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Desafio', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Deixar pra lá', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_78", LoadResult(0))
    CallFunction("set_global_work", [INT(0), INT(1)])
    JUMP('Loc_79')

    Label("Loc_78")

    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])

    Label("Loc_79")

    POP(4)

    Label("Loc_77")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e2a9
    set_current_function("YR_CH_BTL_01_01")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(6153), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions YR_CH_BTL_01_01

    CallFunction("EVENT_BEGIN", [INT(6153)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e354
    set_current_function("YR_CH_BTL_01_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnYRChallengeBattleEnd', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 216,
	nb_sth1 = 0x0,
	array2 = [INT(36592), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.799999237060547), UNDEF(0x0), FLOAT(-43.98500061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-493.06591796875), UNDEF(0x0), FLOAT(2.851999282836914), UNDEF(0x0), FLOAT(48.795989990234375), UNDEF(0x0), FLOAT(324.2149658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(20002), UNDEF(0x0), FLOAT(-493.969970703125), UNDEF(0x0), FLOAT(2.3610000610351562), UNDEF(0x0), FLOAT(58.08799743652344), UNDEF(0x0), FLOAT(358.2689208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions YR_CH_BTL_01_01_END

    CallFunctionFromAnotherScript("system", "OnYRChallengeBattleEnd", [INT(4)])
    CallFunction("set_flag", [INT(36592)])
    CallFunction("camera_rotate", [FLOAT(8.799999237060547), FLOAT(-43.98500061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-493.06591796875), FLOAT(2.851999282836914), FLOAT(48.795989990234375), FLOAT(324.2149658203125)])
    CallFunction("game_set_vehicle_arrange_pos", [INT(20002), FLOAT(-493.969970703125), FLOAT(2.3610000610351562), FLOAT(58.08799743652344), FLOAT(358.2689208984375)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e423
    set_current_function("ST_Fog_Always1")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-160.04296875), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always1

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-160.04296875), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e44d
    set_current_function("ST_Fog_Always2")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-160.04296875), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always2

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-160.04296875), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e477
    set_current_function("ST_Fog_Always3")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-148.77996826171875), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always3

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-148.77996826171875), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e4a1
    set_current_function("ST_Fog_Always4")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-159.5419921875), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always4

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-159.5419921875), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e4cb
    set_current_function("ST_Fog_Always5")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-121.12399291992188), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always5

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-121.12399291992188), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e4f5
    set_current_function("ST_Fog_Always6")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-121.12399291992188), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always6

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-121.12399291992188), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e51f
    set_current_function("ST_Fog_Always7")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-121.72299194335938), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always7

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-121.72299194335938), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e549
    set_current_function("ST_Fog_Always8")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(8.5), UNDEF(0x0)],
    )

#Instructions ST_Fog_Always8

    CallFunction("ST_PLAY", [INT(9027), FLOAT(8.5), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e573
    set_current_function("ST_Fog_Event1")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0)],
    )

#Instructions ST_Fog_Event1

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-180.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e59d
    set_current_function("ST_Fog_Event2")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9027), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0)],
    )

#Instructions ST_Fog_Event2

    CallFunction("ST_PLAY", [INT(9027), FLOAT(-180.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e5c7
    set_current_function("EV_MapJump")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 191,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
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
#original file addr: 0x3e61f
    set_current_function("AV_02B_0004")
    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = ['AV_02B_0004', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(373), UNDEF(0x0)],
    )

#Instructions AV_02B_0004

    CallFunction("map_event_box_set_enable", ['AV_02B_0004', INT(0)])
    CallFunction("avoice_play", [INT(373), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e65e
    set_current_function("AV_03B_0006_1")
    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0006_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0006_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(424), UNDEF(0x0)],
    )

#Instructions AV_03B_0006_1

    CallFunction("map_event_box_set_enable", ['AV_03B_0006_1', INT(0)])
    CallFunction("map_event_box_set_enable", ['AV_03B_0006_2', INT(0)])
    CallFunction("avoice_play", [INT(424), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e6b8
    set_current_function("AV_03B_0006_2")
    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0006_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0006_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(424), UNDEF(0x0)],
    )

#Instructions AV_03B_0006_2

    CallFunction("map_event_box_set_enable", ['AV_03B_0006_1', INT(0)])
    CallFunction("map_event_box_set_enable", ['AV_03B_0006_2', INT(0)])
    CallFunction("avoice_play", [INT(424), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e712
    set_current_function("MP_SPOT_214")
    add_struct(
	id = 216,
	nb_sth1 = 0x0,
	array2 = [INT(3715), UNDEF(0x0)],
    )

#Instructions MP_SPOT_214

    CallFunction("set_flag", [INT(3715)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e730
    set_current_function("MP_SPOT_211")
    add_struct(
	id = 216,
	nb_sth1 = 0x0,
	array2 = [INT(3712), UNDEF(0x0)],
    )

#Instructions MP_SPOT_211

    CallFunction("set_flag", [INT(3712)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3e74e
    set_current_function("TU_02B_00_00")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(4050), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(549.554931640625), UNDEF(0x0), FLOAT(3.434000015258789), UNDEF(0x0), FLOAT(-572.98583984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(551.68896484375), UNDEF(0x0), FLOAT(3.432999610900879), UNDEF(0x0), FLOAT(-572.9619140625), UNDEF(0x0), FLOAT(353.85693359375), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(550.68994140625), UNDEF(0x0), FLOAT(3.434000015258789), UNDEF(0x0), FLOAT(-572.98291015625), UNDEF(0x0), FLOAT(357.990966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(549.554931640625), UNDEF(0x0), FLOAT(3.434000015258789), UNDEF(0x0), FLOAT(-572.98583984375), UNDEF(0x0), FLOAT(315.0399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(549.5029296875), UNDEF(0x0), FLOAT(3.432999610900879), UNDEF(0x0), FLOAT(-574.7587890625), UNDEF(0x0), FLOAT(317.1968994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(549.264892578125), UNDEF(0x0), FLOAT(3.434000015258789), UNDEF(0x0), FLOAT(-573.77783203125), UNDEF(0x0), FLOAT(292.511962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 190,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(372.27392578125), UNDEF(0x0), FLOAT(18.315994262695312), UNDEF(0x0), FLOAT(-491.156005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(371.2239990234375), UNDEF(0x0), FLOAT(8.368999481201172), UNDEF(0x0), FLOAT(-521.8330078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(354.3590087890625), UNDEF(0x0), FLOAT(10.349998474121094), UNDEF(0x0), FLOAT(-495.781005859375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43200), UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(552.5439453125), UNDEF(0x0), FLOAT(6.022998809814453), UNDEF(0x0), FLOAT(-573.25390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(555.829833984375), UNDEF(0x0), FLOAT(5.181999206542969), UNDEF(0x0), FLOAT(-576.617919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(552.558837890625), UNDEF(0x0), FLOAT(4.903999328613281), UNDEF(0x0), FLOAT(-573.23779296875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TU_02B_00_00

    CallFunction("EVENT_BEGIN", [INT(4050)])
    CallFunction("camera_lookat", [FLOAT(549.554931640625), FLOAT(3.434000015258789), FLOAT(-572.98583984375), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(551.68896484375), FLOAT(3.432999610900879), FLOAT(-572.9619140625), FLOAT(353.85693359375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(550.68994140625), FLOAT(3.434000015258789), FLOAT(-572.98291015625), FLOAT(357.990966796875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(549.554931640625), FLOAT(3.434000015258789), FLOAT(-572.98583984375), FLOAT(315.0399169921875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(549.5029296875), FLOAT(3.432999610900879), FLOAT(-574.7587890625), FLOAT(317.1968994140625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(549.264892578125), FLOAT(3.434000015258789), FLOAT(-573.77783203125), FLOAT(292.511962890625)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(372.27392578125), FLOAT(18.315994262695312), FLOAT(-491.156005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(371.2239990234375), FLOAT(8.368999481201172), FLOAT(-521.8330078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(354.3590087890625), FLOAT(10.349998474121094), FLOAT(-495.781005859375), INT(4), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43200)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(552.5439453125), FLOAT(6.022998809814453), FLOAT(-573.25390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(555.829833984375), FLOAT(5.181999206542969), FLOAT(-576.617919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(552.558837890625), FLOAT(4.903999328613281), FLOAT(-573.23779296875), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3ed4e
    set_current_function("TU_02B_00_00_END")
    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(35203), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M[2]#B_0><K>', UNDEF(0x0), '(Oh, right. There was that new <C2>Awakening<C0>', UNDEF(0x0), INT(10), UNDEF(0x0), 'shard function. Something about channeling the', UNDEF(0x0), INT(10), UNDEF(0x0), "user's source of power?)", UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M[0]#B_0><K>', UNDEF(0x0), "(Wonder if this'd be a good time to give it a test", UNDEF(0x0), INT(10), UNDEF(0x0), 'drive?)', UNDEF(0x0)],
    )

    add_struct(
	id = 233,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 231,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(3554), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(549.554931640625), UNDEF(0x0), FLOAT(3.434000015258789), UNDEF(0x0), FLOAT(-572.98583984375), UNDEF(0x0), FLOAT(324.052978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.505996704101562), UNDEF(0x0), FLOAT(-43.433990478515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(143), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TU_02B_00_00_END

    CallFunction("flag", [INT(35203)])
    JumpWhenFalse("Loc_80", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(23), '<#E[1]#M[2]#B_0><K>', '(Ah, é mesmo. Tinha aquela nova função do shard de <C2>Despertar<C0>.', INT(10), 'Algo sobre canalizar a', INT(10), 'fonte de poder do usuário?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M[0]#B_0><K>', '(Será que agora seria uma boa hora para fazer um teste', INT(10), 'drive?)'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("HELP_SHOW", [INT(124), INT(0), INT(0), INT(0)])

    Label("Loc_80")

    CallFunction("chr_status_add_craft", [INT(23), INT(3554)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(549.554931640625), FLOAT(3.434000015258789), FLOAT(-572.98583984375), FLOAT(324.052978515625)])
    CallFunction("camera_rotate", [FLOAT(13.505996704101562), FLOAT(-43.433990478515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("TU_EVENT_END_HEADER", [])
    CallFunction("HELP_SHOW", [INT(143), INT(0), INT(0), INT(0)])
    CallFunction("TU_EVENT_END_FOOTER", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()