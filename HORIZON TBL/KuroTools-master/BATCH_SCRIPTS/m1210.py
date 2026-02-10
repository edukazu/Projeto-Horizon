from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m1210",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_03B_0012",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0012_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0012_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0013",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0014",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0014_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0014_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0014_3",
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
	name= "CHR_LOOK_RESET",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842)],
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
	name= "EFFECT_PLAY_CHR",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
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
	name= "EV_03B_17_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_17_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00_LOOK_KEVIN",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00_TURN_ASHEN",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00_TURN_LUCREZIA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00_TURN_RIXIA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_00_TURN_ZITA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01_TURN_GOTCH",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01_TURN_LILA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01_TURN_LUCREZIA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01_TURN_MARIELLE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_18_01_TURN_MINT",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_24_04",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_24_04_END",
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
	name= "OBJ_SET_POS",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "ST_Other_Road",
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
	name= "TK_MARCUS",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_SESAR",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_T0002_ENGINEER",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_ASHEN",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_GOTCH",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_LILA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_MARIELLE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_RIXIA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_ZITA",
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
	name= "btl_unlock_enemy_note_flag",
	input_args  = [UNDEF(0x2)],
	output_args = [],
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
	name= "camera_follow_chr_reset",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "camera_lookat_chr2",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_get_monitor_offscreen_id",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_move_to_chr_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0)],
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
	name= "chr_register_monitor_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_joint_scl",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_monitor",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "event_get_mode",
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
	name= "game_unlock_timely_words",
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
	name= "map_obj_set_pos",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_rot",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_stealth_distance",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1)],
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
	name= "party_change",
	input_args  = [UNDEF(0x1)],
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
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_create_layout",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_play_layout_anime",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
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
	name= "screen_blur_end",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x1cb8c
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
#original file addr: 0x1cb9e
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
#original file addr: 0x1cbb4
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
#original file addr: 0x1cbca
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
#original file addr: 0x1cbe5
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
#original file addr: 0x1cbfb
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
#original file addr: 0x1cc25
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
#original file addr: 0x1cc40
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
#original file addr: 0x1cc5b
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
#original file addr: 0x1cc80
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
#original file addr: 0x1cca0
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
#original file addr: 0x1ccca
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
#original file addr: 0x1cce5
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
#original file addr: 0x1cd19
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
#original file addr: 0x1cd43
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
#original file addr: 0x1cd59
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
#original file addr: 0x1cd74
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
#original file addr: 0x1cd94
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
#original file addr: 0x1cdbe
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
#original file addr: 0x1cde8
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
#original file addr: 0x1cdfe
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
#original file addr: 0x1ce23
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
#original file addr: 0x1ce4d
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
#original file addr: 0x1ce68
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
#original file addr: 0x1ce88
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
#original file addr: 0x1ceb7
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
#original file addr: 0x1cee6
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
#original file addr: 0x1cf15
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
#original file addr: 0x1cf3a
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
#original file addr: 0x1cf5f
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
#original file addr: 0x1cf7a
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
#original file addr: 0x1cf90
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
#original file addr: 0x1cfb5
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
#original file addr: 0x1cfda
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
#original file addr: 0x1cff0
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
#original file addr: 0x1cffd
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
#original file addr: 0x1d01d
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
#original file addr: 0x1d056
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
#original file addr: 0x1d071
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
#original file addr: 0x1d083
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
#original file addr: 0x1d099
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
#original file addr: 0x1d0a6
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
#original file addr: 0x1d0bd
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
#original file addr: 0x1d0d3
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
#original file addr: 0x1d0e9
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
#original file addr: 0x1d104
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
#original file addr: 0x1d12e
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
#original file addr: 0x1d149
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
#original file addr: 0x1d164
    set_current_function("map_obj_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_pos

    Command("Cmd_map_25", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d189
    set_current_function("map_obj_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_rot

    Command("Cmd_map_26", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d1ae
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
#original file addr: 0x1d1c0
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
#original file addr: 0x1d1d6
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
#original file addr: 0x1d1ec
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
#original file addr: 0x1d211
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
#original file addr: 0x1d22c
    set_current_function("map_obj_set_stealth_distance")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(109), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_stealth_distance

    Command("Cmd_map_6D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d24c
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
#original file addr: 0x1d271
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
#original file addr: 0x1d291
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
#original file addr: 0x1d2b1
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
#original file addr: 0x1d2ea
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
#original file addr: 0x1d305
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
#original file addr: 0x1d325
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
#original file addr: 0x1d340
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
#original file addr: 0x1d35b
    set_current_function("chr_set_joint_scl")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_scl

    Command("Cmd_characters_85", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d394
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
#original file addr: 0x1d3c8
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d407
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
#original file addr: 0x1d446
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
#original file addr: 0x1d458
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
#original file addr: 0x1d482
    set_current_function("chr_set_monitor")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(216), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_monitor

    Command("Cmd_Auto_Fix_1_216", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d4ac
    set_current_function("chr_get_monitor_offscreen_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(218), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_get_monitor_offscreen_id

    Command("Cmd_Auto_Fix_1_218", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d4c3
    set_current_function("chr_register_monitor_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_register_monitor_chr

    Command("Cmd_Auto_Fix_1_219", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d4e3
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
#original file addr: 0x1d4f9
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
#original file addr: 0x1d510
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
#original file addr: 0x1d52b
    set_current_function("camera_lookat_chr2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr2

    Command("Cmd_camera_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d564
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
#original file addr: 0x1d598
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
#original file addr: 0x1d5c7
    set_current_function("camera_follow_chr_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_reset

    Command("Cmd_camera_21", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d5dd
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
#original file addr: 0x1d5fd
    set_current_function("btl_unlock_enemy_note_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_unlock_enemy_note_flag

    Command("Cmd_btl_5E", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d613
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
#original file addr: 0x1d63d
    set_current_function("TALK_END")
    add_struct(
	id = 129,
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
#original file addr: 0x1d686
    set_current_function("ST_PLAY")
    add_struct(
	id = 141,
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
#original file addr: 0x1d6d6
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
#original file addr: 0x1d6f5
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
#original file addr: 0x1d71c
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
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
#original file addr: 0x1d77d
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
#original file addr: 0x1d795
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
#original file addr: 0x1d7b9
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
#original file addr: 0x1d7c2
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
#original file addr: 0x1d7cf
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
#original file addr: 0x1d7dc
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
#original file addr: 0x1d7fc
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
#original file addr: 0x1d817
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
#original file addr: 0x1d824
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
#original file addr: 0x1d83a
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
#original file addr: 0x1d85a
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
#original file addr: 0x1d867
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
#original file addr: 0x1d87d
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
#original file addr: 0x1d8a2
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
#original file addr: 0x1d8d1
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
#original file addr: 0x1d8f6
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
#original file addr: 0x1d94d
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
#original file addr: 0x1d9a4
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
#original file addr: 0x1d9ce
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
#original file addr: 0x1d9e9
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
#original file addr: 0x1da0e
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
#original file addr: 0x1da4e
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
#original file addr: 0x1da82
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
#original file addr: 0x1da98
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
#original file addr: 0x1daae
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
#original file addr: 0x1dadd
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
#original file addr: 0x1db02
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
#original file addr: 0x1db2c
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
#original file addr: 0x1db56
    set_current_function("portrait_create_layout")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create_layout

    Command("Cmd_portraits_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1db71
    set_current_function("portrait_play_layout_anime")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_play_layout_anime

    Command("Cmd_portraits_0B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1db91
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
#original file addr: 0x1dbcf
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
#original file addr: 0x1dbea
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
#original file addr: 0x1dc00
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
#original file addr: 0x1dc20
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
#original file addr: 0x1dc3b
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
#original file addr: 0x1dc65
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
#original file addr: 0x1dc8a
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
#original file addr: 0x1dca1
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
#original file addr: 0x1dcb7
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
#original file addr: 0x1dcd7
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
#original file addr: 0x1dced
    set_current_function("CROSS_FADE")
    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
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
#original file addr: 0x1dd2d
    set_current_function("DOF_ON")
    add_struct(
	id = 174,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 177,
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
#original file addr: 0x1dddb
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
#original file addr: 0x1de11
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
#original file addr: 0x1de47
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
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
#original file addr: 0x1de90
    set_current_function("PARTY_LOOK_CHR")
    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 92,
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
#original file addr: 0x1efaf
    set_current_function("PARTY_SETARM")
    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
    JumpWhenFalse("Loc_40", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_40")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_41", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_41")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_42", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_42")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_43", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_43")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_44", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_44")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_45", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_45")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_46", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_46")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_47", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_47")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_48", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_48")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_49", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_49")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_50", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_50")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_51", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_51")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_52", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_52")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_53", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_53")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_54", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_54")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_55", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_55")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_56", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_56")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_57", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_57")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_58", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_58")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_59", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_59")

    CallFunction("party_is_join", [INT(108), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(108)])
    JumpWhenFalse("Loc_60", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(108), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(108), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_60")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_61", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_61")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_62", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_62")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_63", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_63")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_64", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_64")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_65", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_65")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_66", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_66")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_67", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_67")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_68", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_68")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_69", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_69")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_70", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_70")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_71", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_71")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_72", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_72")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2003a
    set_current_function("PARTY_FACE")
    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_FACE

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_73", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(0), LoadVar("PARAM_0")])

    Label("Loc_73")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_74", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(15), LoadVar("PARAM_0")])

    Label("Loc_74")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_75", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(1), LoadVar("PARAM_0")])

    Label("Loc_75")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_76", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(2), LoadVar("PARAM_0")])

    Label("Loc_76")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_77", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(3), LoadVar("PARAM_0")])

    Label("Loc_77")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_78", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(6), LoadVar("PARAM_0")])

    Label("Loc_78")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_79", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(4), LoadVar("PARAM_0")])

    Label("Loc_79")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_80", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(10), LoadVar("PARAM_0")])

    Label("Loc_80")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_81", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(5), LoadVar("PARAM_0")])

    Label("Loc_81")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_82", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(11), LoadVar("PARAM_0")])

    Label("Loc_82")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_83", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(9), LoadVar("PARAM_0")])

    Label("Loc_83")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_84", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(8), LoadVar("PARAM_0")])

    Label("Loc_84")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_85", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(63), LoadVar("PARAM_0")])

    Label("Loc_85")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_86", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(62), LoadVar("PARAM_0")])

    Label("Loc_86")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_87", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(107), LoadVar("PARAM_0")])

    Label("Loc_87")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_88", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(12), LoadVar("PARAM_0")])

    Label("Loc_88")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_89", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(13), LoadVar("PARAM_0")])

    Label("Loc_89")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_90", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(7), LoadVar("PARAM_0")])

    Label("Loc_90")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_91", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(14), LoadVar("PARAM_0")])

    Label("Loc_91")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_92", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(112), LoadVar("PARAM_0")])

    Label("Loc_92")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_93", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(159), LoadVar("PARAM_0")])

    Label("Loc_93")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_94", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(17), LoadVar("PARAM_0")])

    Label("Loc_94")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_95", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(18), LoadVar("PARAM_0")])

    Label("Loc_95")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_96", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(19), LoadVar("PARAM_0")])

    Label("Loc_96")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_97", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(149), LoadVar("PARAM_0")])

    Label("Loc_97")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_98", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(151), LoadVar("PARAM_0")])

    Label("Loc_98")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_99", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(152), LoadVar("PARAM_0")])

    Label("Loc_99")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_100", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(20), LoadVar("PARAM_0")])

    Label("Loc_100")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_101", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(22), LoadVar("PARAM_0")])

    Label("Loc_101")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_102", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(21), LoadVar("PARAM_0")])

    Label("Loc_102")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_103", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(169), LoadVar("PARAM_0")])

    Label("Loc_103")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_104", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(23), LoadVar("PARAM_0")])

    Label("Loc_104")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_105", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(24), LoadVar("PARAM_0")])

    Label("Loc_105")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_106", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(173), LoadVar("PARAM_0")])

    Label("Loc_106")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_107", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(183), LoadVar("PARAM_0")])

    Label("Loc_107")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_108", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(121), LoadVar("PARAM_0")])

    Label("Loc_108")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20c15
    set_current_function("CHR_SHOW")
    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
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
#original file addr: 0x20c54
    set_current_function("CHR_ERASE")
    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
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
#original file addr: 0x20c93
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20cd5
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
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
	id = 167,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 167,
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
#original file addr: 0x20dc0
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
#original file addr: 0x20df0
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
#original file addr: 0x20e15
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
#original file addr: 0x20e3a
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 166,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 168,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_109", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_110')

    Label("Loc_109")

    JumpWhenFalse("Loc_111", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_110')

    Label("Loc_111")

    JumpWhenFalse("Loc_112", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_110')

    Label("Loc_112")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_110")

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
#original file addr: 0x21094
    set_current_function("OBJ_SET_POS")
    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions OBJ_SET_POS

    CallFunction("map_obj_set_pos", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    CallFunction("map_obj_set_rot", [LoadVar("PARAM_4"), INT(0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x210e7
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 125,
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
#original file addr: 0x21176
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
#original file addr: 0x2119a
    set_current_function("Init")
    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = ['t_mon_m1210', UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = ['t_npc_m1210', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_m1210'])
    CallFunction("map_load_npc_table", ['t_npc_m1210'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x211cd
    set_current_function("Reinit")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2840), UNDEF(0x0)],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(2840), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2841), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunction("Tbox_SET", [])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(0), INT(2840), INT(0)])
    CallFunction("set_flag", [INT(2840)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(1), INT(2841), INT(0)])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21275
    set_current_function("LPST_setting")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_113", LoadResult(0))

    Label("Loc_113")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2129a
    set_current_function("OBJECT_setting")
    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = ['vplane060', UNDEF(0x0), 'landing', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = ['vplane060', UNDEF(0x0), 'hatch_opne', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = ['l1_vplane000', UNDEF(0x0), INT(80), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = ['vplane060', UNDEF(0x0), 'landing', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = ['vplane060', UNDEF(0x0), 'hatch_opne', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = ['l1_vplane000', UNDEF(0x0), INT(80), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_group_set_noload", ['EV_ship_mel'])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_114", LoadResult(0))
    CallFunction("global_work", [INT(12)])
    AssignVar("VAR_0", equal(LoadResult(0), INT(17)))
    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_114", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("map_group_reset_noload", ['EV_ship_mel'])

    Label("Loc_114")

    CallFunction("map_obj_play_animeclip", ['vplane060', 'landing', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['vplane060', 'hatch_opne', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_stealth_distance", ['l1_vplane000', INT(80), INT(200)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x213a0
    set_current_function("Tbox_SET")
#Instructions Tbox_SET

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x213a9
    set_current_function("TK_npc_setting_RIXIA")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0), 'AniAttachEQU0329Megane', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_RIXIA

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_115", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(65534), INT(3), 'AniAttachWeaponDisarm', INT(0)])
    Command("SetAnimation", [INT(65534), INT(4), 'AniAttachEQU0329Megane', INT(0)])

    Label("Loc_115")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21425
    set_current_function("TK_npc_setting_ZITA")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_ZITA

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_116", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E_2#M_2#B_0'])

    Label("Loc_116")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21465
    set_current_function("TK_npc_setting_ASHEN")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_ASHEN

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_117", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E_2#M_2#B_0'])

    Label("Loc_117")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x214a5
    set_current_function("TK_npc_setting_MARIELLE")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_MARIELLE

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_118", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E_2#M_2#B_0'])

    Label("Loc_118")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x214e5
    set_current_function("TK_npc_setting_GOTCH")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_GOTCH

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_119", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E_2#M_2#B_0'])

    Label("Loc_119")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21525
    set_current_function("TK_npc_setting_LILA")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_LILA

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_120", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E_2#M_2#B_0'])

    Label("Loc_120")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21565
    set_current_function("TK_SESAR")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "We're all here to help you fulfill your mission.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'We pray for your safe return, Father Kevin. For both', UNDEF(0x0), INT(10), UNDEF(0x0), "your own sake and Sister Ries'.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "May Aidios' protection be with you...", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(33053), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), '<k>And also with you. Sorry to make you all worry about', UNDEF(0x0), INT(10), UNDEF(0x0), 'me so much.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<k>Oh, right. And you went and picked up that car we', UNDEF(0x0), INT(10), UNDEF(0x0), 'left back at the tower ruins, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), "<k>Realized I hadn't thanked you for that yet, so...thanks", UNDEF(0x0), INT(10), UNDEF(0x0), 'a bunch.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Oh, no thanks necessary, Father. That sort of cleanup', UNDEF(0x0), INT(10), UNDEF(0x0), "is what we're here for, so don't worry about it.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 178,
	nb_sth1 = 0x0,
	array2 = [INT(33053), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_SESAR

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_121", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(6200), '<#E_0#M_0#B_0>', 'Estamos todos aqui para ajudar você a cumprir sua missão.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6200), '<#E_0#M_0#B_0>', 'Rezamos pelo seu retorno seguro, Padre Kevin. Pelo seu', INT(10), 'próprio bem e pelo da Irmã Ries.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6200), '<#E_0#M_0#B_0>', 'Que a proteção de Aidios esteja com você...'])
    CallFunction("wait_prompt", [])
    CallFunction("flag", [INT(33053)])
    JumpWhenFalse("Loc_121", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(23), '<#E_6#M_4#B_0>', '<k>E com vocês também. Desculpa fazer todos se preocuparem', INT(10), 'tanto comigo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', '<k>Ah, é. E vocês foram lá e pegaram aquele carro que', INT(10), 'deixamos nas ruínas da torre, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_4#B_0>', '<k>Percebi que não tinha agradecido por isso ainda, então...', INT(10), 'valeu mesmo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6200), '<#E_0#M_0#B_0>', 'Ah, não precisa agradecer, Padre. Esse tipo de limpeza', INT(10), 'é o nosso trabalho, então não se preocupe.'])
    CallFunction("wait_prompt", [])
    CallFunction("set_flag", [INT(33053)])

    Label("Loc_121")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21733
    set_current_function("TK_MARCUS")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Sorry to repeat myself, but please be careful, Father', UNDEF(0x0), INT(10), UNDEF(0x0), 'Kevin. At this point, anything could happen...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'If there are any supplies we can get for you, be sure to', UNDEF(0x0), INT(10), UNDEF(0x0), "let us know. We'll do our best to get you whatever", UNDEF(0x0), INT(10), UNDEF(0x0), 'you need.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MARCUS

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_122", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(6201), '<#E_0#M_0#B_0>', 'Desculpa me repetir, mas por favor tenha cuidado, Padre', INT(10), 'Kevin. A essa altura, qualquer coisa pode acontecer...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6201), '<#E_0#M_0#B_0>', 'Se tiver algum suprimento que possamos conseguir, não deixe de', INT(10), 'nos avisar. Faremos o possível para trazer o que', INT(10), 'precisar.'])
    CallFunction("wait_prompt", [])

    Label("Loc_122")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x217f4
    set_current_function("TK_T0002_ENGINEER")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(32317), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12895), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I never thought the day would come when I'd set foot", UNDEF(0x0), INT(10), UNDEF(0x0), 'here...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12895), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I can't help but feel it'd be disrespectful to go any", UNDEF(0x0), INT(10), UNDEF(0x0), 'farther than this.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12895), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Please look after Her Highness. For our part, we'll do", UNDEF(0x0), INT(10), UNDEF(0x0), 'our best to support you as much as we can.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_T0002_ENGINEER

    CallFunction("flag", [INT(32317)])
    JumpWhenFalse("Loc_123", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12895), '<#E_0#M_0#B_0>', 'Nunca pensei que chegaria o dia em que eu pisaria', INT(10), 'aqui...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12895), '<#E_0#M_0#B_0>', 'Não consigo deixar de sentir que seria desrespeitoso ir mais', INT(10), 'longe do que isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12895), '<#E_0#M_0#B_0>', 'Por favor, cuide de Sua Alteza. Da nossa parte, faremos o', INT(10), 'melhor para apoiar vocês o máximo que pudermos.'])
    CallFunction("wait_prompt", [])

    Label("Loc_123")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x218dc
    set_current_function("EV_03B_17_01")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(842), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(99.56399536132812), UNDEF(0x0), FLOAT(39.00799560546875), UNDEF(0x0), FLOAT(-251.8299560546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(59.218994140625), UNDEF(0x0), FLOAT(9.397998809814453), UNDEF(0x0), FLOAT(-301.2589111328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3b18', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_3b18_01', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), 'layout/ev_directing.lay', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vplane060', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['vplane060', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0299997329711914), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'fly', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(64.64999389648438), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0), FLOAT(-254.177978515625), UNDEF(0x0), FLOAT(224.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(65.28900146484375), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0), FLOAT(-254.1209716796875), UNDEF(0x0), FLOAT(224.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(64.69400024414062), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0), FLOAT(-255.29498291015625), UNDEF(0x0), FLOAT(225.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(66.00497436523438), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0), FLOAT(-254.94598388671875), UNDEF(0x0), FLOAT(224.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(65.72998046875), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0), FLOAT(-255.7249755859375), UNDEF(0x0), FLOAT(224.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(59.084991455078125), UNDEF(0x0), FLOAT(10.56399917602539), UNDEF(0x0), FLOAT(-257.35791015625), UNDEF(0x0), FLOAT(240.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(62.457000732421875), UNDEF(0x0), FLOAT(10.538997650146484), UNDEF(0x0), FLOAT(-260.81494140625), UNDEF(0x0), FLOAT(210.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(102.864990234375), UNDEF(0x0), FLOAT(44.235992431640625), UNDEF(0x0), FLOAT(-240.375), UNDEF(0x0), FLOAT(197.99298095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['e45isu02', UNDEF(0x0), FLOAT(2.255000114440918), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), FLOAT(-12.859996795654297), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 185,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_4035', UNDEF(0x0)],
    )

    add_struct(
	id = 186,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 165,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(41210), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(95.13800048828125), UNDEF(0x0), FLOAT(27.69300079345703), UNDEF(0x0), FLOAT(-267.0849609375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(66.63998413085938), UNDEF(0x0), FLOAT(16.500999450683594), UNDEF(0x0), FLOAT(-292.3330078125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(81.44497680664062), UNDEF(0x0), FLOAT(-17.449996948242188), UNDEF(0x0), FLOAT(-306.3289794921875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41613), UNDEF(0x0), FLOAT(-9.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'landing_out_anime', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42057), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(41613), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(42057), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41465), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41536), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42181), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "...We've arrived at our destination. Stabilizers", UNDEF(0x0), INT(10), UNDEF(0x0), 'all green.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Calculating quality of external environment. All crew,', UNDEF(0x0), INT(10), UNDEF(0x0), 'please ensure that our guests do not exit the vehicle.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.57798767089844), UNDEF(0x0), FLOAT(11.452999114990234), UNDEF(0x0), FLOAT(-259.305908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.27198791503906), UNDEF(0x0), FLOAT(11.46500015258789), UNDEF(0x0), FLOAT(-256.7569580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.641998291015625), UNDEF(0x0), FLOAT(11.453998565673828), UNDEF(0x0), FLOAT(-259.2459716796875), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.25), UNDEF(0x0), FLOAT(11.46500015258789), UNDEF(0x0), FLOAT(-256.7779541015625), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.8179931640625), UNDEF(0x0), FLOAT(14.105998992919922), UNDEF(0x0), FLOAT(-255.1300048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.85499572753906), UNDEF(0x0), FLOAT(13.553997039794922), UNDEF(0x0), FLOAT(-256.6099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.74398803710938), UNDEF(0x0), FLOAT(14.022998809814453), UNDEF(0x0), FLOAT(-255.2139892578125), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(62.54399108886719), UNDEF(0x0), FLOAT(13.413997650146484), UNDEF(0x0), FLOAT(-256.701904296875), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Beginning calculations of atmospheric components.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Oxygen content at standard values.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Measuring radiation levels in the area. Soil samples', UNDEF(0x0), INT(10), UNDEF(0x0), 'collected...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(81.56097412109375), UNDEF(0x0), FLOAT(-17.61199951171875), UNDEF(0x0), FLOAT(-305.971923828125), UNDEF(0x0), FLOAT(197.7569580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(80.64498901367188), UNDEF(0x0), FLOAT(-21.277000427246094), UNDEF(0x0), FLOAT(-308.6658935546875), UNDEF(0x0), FLOAT(197.220947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Radiation levels sitting within acceptable range.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Father Kevin, you have permission to disembark.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 183,
	nb_sth1 = 0x0,
	array2 = [INT(42181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(10.87099838256836), UNDEF(0x0), FLOAT(0.29399991035461426), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11299997568130493), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 172,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(42057), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'hatch_open_anime', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(22.870994567871094), UNDEF(0x0), FLOAT(359.85400390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(41536), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.EvTimingStopSE_01', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(42057), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'S...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Keep your guard up, just in case.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(79.32699584960938), UNDEF(0x0), FLOAT(-23.496994018554688), UNDEF(0x0), FLOAT(-312.9169921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvFootSE_06', UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-3.809000015258789), UNDEF(0x0), FLOAT(56.98399353027344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41103), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5008), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(75.30398559570312), UNDEF(0x0), FLOAT(-14.407997131347656), UNDEF(0x0), FLOAT(-324.1939697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(110.9019775390625), UNDEF(0x0), FLOAT(-11.38699722290039), UNDEF(0x0), FLOAT(-351.56494140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(73.15399169921875), UNDEF(0x0), FLOAT(-11.480998992919922), UNDEF(0x0), FLOAT(-326.8839111328125), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(110.69497680664062), UNDEF(0x0), FLOAT(-10.930999755859375), UNDEF(0x0), FLOAT(-351.81298828125), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 171,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[5]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[5]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(76.77499389648438), UNDEF(0x0), FLOAT(-23.384994506835938), UNDEF(0x0), FLOAT(-313.427978515625), UNDEF(0x0), FLOAT(266.8189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(77.41799926757812), UNDEF(0x0), FLOAT(-23.40399932861328), UNDEF(0x0), FLOAT(-312.864990234375), UNDEF(0x0), FLOAT(266.8189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(79.18399047851562), UNDEF(0x0), FLOAT(-23.493995666503906), UNDEF(0x0), FLOAT(-313.0928955078125), UNDEF(0x0), FLOAT(266.8189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(78.59500122070312), UNDEF(0x0), FLOAT(-23.48199462890625), UNDEF(0x0), FLOAT(-313.822998046875), UNDEF(0x0), FLOAT(266.8189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(77.66598510742188), UNDEF(0x0), FLOAT(-23.444000244140625), UNDEF(0x0), FLOAT(-314.1099853515625), UNDEF(0x0), FLOAT(266.8189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(64.26998901367188), UNDEF(0x0), FLOAT(-22.795997619628906), UNDEF(0x0), FLOAT(-314.1229248046875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(64.55499267578125), UNDEF(0x0), FLOAT(-22.797996520996094), UNDEF(0x0), FLOAT(-313.5799560546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(65.98699951171875), UNDEF(0x0), FLOAT(-22.871994018554688), UNDEF(0x0), FLOAT(-313.826904296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(65.35198974609375), UNDEF(0x0), FLOAT(-22.857994079589844), UNDEF(0x0), FLOAT(-314.5589599609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(64.65399169921875), UNDEF(0x0), FLOAT(-22.83099365234375), UNDEF(0x0), FLOAT(-314.8330078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.072998046875), UNDEF(0x0), FLOAT(-16.480995178222656), UNDEF(0x0), FLOAT(-259.10693359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.76099395751953), UNDEF(0x0), FLOAT(-13.449996948242188), UNDEF(0x0), FLOAT(-294.60400390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.294998168945312), UNDEF(0x0), FLOAT(-16.9739990234375), UNDEF(0x0), FLOAT(-258.9649658203125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.508995056152344), UNDEF(0x0), FLOAT(-13.27199935913086), UNDEF(0x0), FLOAT(-296.6549072265625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(150.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(64.2659912109375), UNDEF(0x0), FLOAT(-23.097000122070312), UNDEF(0x0), FLOAT(-314.1339111328125), UNDEF(0x0), FLOAT(266.802978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(64.52499389648438), UNDEF(0x0), FLOAT(-23.093994140625), UNDEF(0x0), FLOAT(-313.365966796875), UNDEF(0x0), FLOAT(266.7879638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(65.5479736328125), UNDEF(0x0), FLOAT(-23.19300079345703), UNDEF(0x0), FLOAT(-314.951904296875), UNDEF(0x0), FLOAT(266.79296875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(65.19497680664062), UNDEF(0x0), FLOAT(-23.147994995117188), UNDEF(0x0), FLOAT(-314.10498046875), UNDEF(0x0), FLOAT(266.781982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(64.64599609375), UNDEF(0x0), FLOAT(-23.138999938964844), UNDEF(0x0), FLOAT(-314.927001953125), UNDEF(0x0), FLOAT(266.7760009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(750), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), 'July 12th, 10:32AM', UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-78.23699951171875), UNDEF(0x0), FLOAT(-13.949996948242188), UNDEF(0x0), FLOAT(-360.3280029296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-63.761993408203125), UNDEF(0x0), FLOAT(-14.073997497558594), UNDEF(0x0), FLOAT(-365.616943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-78.34100341796875), UNDEF(0x0), FLOAT(-13.837997436523438), UNDEF(0x0), FLOAT(-360.6239013671875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-63.36199951171875), UNDEF(0x0), FLOAT(-14.02499771118164), UNDEF(0x0), FLOAT(-365.741943359375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(155), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(157), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(750), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), 'The Republic, Northeast Region, Vichy County', UNDEF(0x0), INT(10), UNDEF(0x0), 'The Former Creil Village, Former Site of the Old Road', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.21798706054688), UNDEF(0x0), FLOAT(-21.910995483398438), UNDEF(0x0), FLOAT(-312.85498046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.125), UNDEF(0x0), FLOAT(-117.69400024414062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.711999893188477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.987998962402344), UNDEF(0x0), FLOAT(5.69999885559082), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(5.69999885559082), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), 'end', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.46697998046875), UNDEF(0x0), FLOAT(-21.745994567871094), UNDEF(0x0), FLOAT(-313.948974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.444999694824219), UNDEF(0x0), FLOAT(130.0260009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9489998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37978), UNDEF(0x0), 'This all just...feels so unreal...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.336997985839844), UNDEF(0x0), FLOAT(-14.015998840332031), UNDEF(0x0), FLOAT(-355.2109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2849999666213989), UNDEF(0x0), FLOAT(-87.2139892578125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.844993591308594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.219993591308594), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37979), UNDEF(0x0), 'Yeah... Hard to believe this used to be the road', UNDEF(0x0), INT(10), UNDEF(0x0), 'to Creil.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.947998046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.8509521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.404998779296875), UNDEF(0x0), FLOAT(61.18598937988281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37980), UNDEF(0x0), 'I remember us walking on it, too. And Nadia saying', UNDEF(0x0), INT(10), UNDEF(0x0), 'it was like we were going on a picnic.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37981), UNDEF(0x0), "That's right. You guys actually came here two years", UNDEF(0x0), INT(10), UNDEF(0x0), "ago, didn't you?", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37982), UNDEF(0x0), 'Indeed we did. After the fallout from the Retributive', UNDEF(0x0), INT(10), UNDEF(0x0), 'Tower incident managed to settle down a bit.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[#70s332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(63.92298889160156), UNDEF(0x0), FLOAT(-20.967994689941406), UNDEF(0x0), FLOAT(-313.7159423828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(70.83099365234375), UNDEF(0x0), FLOAT(-21.14599609375), UNDEF(0x0), FLOAT(-310.85498046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.08297729492188), UNDEF(0x0), FLOAT(-21.357994079589844), UNDEF(0x0), FLOAT(-314.074951171875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(310.5679931640625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), "Just for the record, our target's in the ruins up ahead.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Made her way there at the crack of dawn, apparently.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(217.94195556640625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(135.322998046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(100.85699462890625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(160.23394775390625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[#70s332]#M_2#B_0><KR>', UNDEF(0x0), "Hard to say what she's up to, but I think it's safe to", UNDEF(0x0), INT(10), UNDEF(0x0), "assume she hasn't left yet.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0><KR>', UNDEF(0x0), "Though even if she had, the saint's eye and Iscariot", UNDEF(0x0), INT(10), UNDEF(0x0), "would've been alerted immediately.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.52499389648438), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.9359130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8789999485015869), UNDEF(0x0), FLOAT(137.9229736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.602999687194824), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '...All right, gang. Shall we?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[#70s32]#M_2#B_0>', UNDEF(0x0), "It's time for me to do my job—and time for you to", UNDEF(0x0), INT(10), UNDEF(0x0), 'make good on your promise.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.37298583984375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-313.7080078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.73699951171875), UNDEF(0x0), FLOAT(-10.21099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6929998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[33333332]#M_2#B_0>', UNDEF(0x0), "Yeah. Let's get going.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-7.079999923706055), UNDEF(0x0), FLOAT(-15.522998809814453), UNDEF(0x0), FLOAT(-344.31591796875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[#70s3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "...I'm sensing something strange. Maybe a monster?", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.33099365234375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.25390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.502998352050781), UNDEF(0x0), FLOAT(53.02899169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7880001068115234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(68.906982421875), UNDEF(0x0), FLOAT(-23.018997192382812), UNDEF(0x0), FLOAT(-314.0709228515625), UNDEF(0x0), FLOAT(263.31494140625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(69.78097534179688), UNDEF(0x0), FLOAT(-23.074996948242188), UNDEF(0x0), FLOAT(-314.68701171875), UNDEF(0x0), FLOAT(264.7999267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[#80s9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[#70s10]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#80s32]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(247.9429931640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(239.29595947265625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-7.079999923706055), UNDEF(0x0), FLOAT(-15.522998809814453), UNDEF(0x0), FLOAT(-344.31591796875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-7.079999923706055), UNDEF(0x0), FLOAT(-15.522998809814453), UNDEF(0x0), FLOAT(-344.31591796875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-7.079999923706055), UNDEF(0x0), FLOAT(-15.522998809814453), UNDEF(0x0), FLOAT(-344.31591796875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-7.079999923706055), UNDEF(0x0), FLOAT(-15.522998809814453), UNDEF(0x0), FLOAT(-344.31591796875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "I'm receiving a signal from up ahead as well... I have", UNDEF(0x0), INT(10), UNDEF(0x0), 'to say, it has me a little curious.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'Reinforcements from our friends, perhaps? Or', UNDEF(0x0), INT(10), UNDEF(0x0), 'maybe...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(68.2030029296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.8189697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(64.73199462890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.6849365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(68.20498657226562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.7119140625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(67.833984375), UNDEF(0x0), FLOAT(-23.2969970703125), UNDEF(0x0), FLOAT(-314.1968994140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(68.24899291992188), UNDEF(0x0), FLOAT(-23.339996337890625), UNDEF(0x0), FLOAT(-314.85498046875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Father Kevin, everyone. Please take care.', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(59.459991455078125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(118.76699829101562), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(84.64898681640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(93.87799072265625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(110.27297973632812), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(68.14498901367188), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-314.5360107421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.22299998998641968), UNDEF(0x0), FLOAT(101.54898071289062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.339999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(64.28500366210938), UNDEF(0x0), FLOAT(-23.087997436523438), UNDEF(0x0), FLOAT(-313.9609375), UNDEF(0x0), FLOAT(93.87799072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(64.718994140625), UNDEF(0x0), FLOAT(-23.0989990234375), UNDEF(0x0), FLOAT(-313.43798828125), UNDEF(0x0), FLOAT(110.27297973632812), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(65.5479736328125), UNDEF(0x0), FLOAT(-23.195999145507812), UNDEF(0x0), FLOAT(-314.951904296875), UNDEF(0x0), FLOAT(59.459991455078125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(65.19198608398438), UNDEF(0x0), FLOAT(-23.144996643066406), UNDEF(0x0), FLOAT(-314.222900390625), UNDEF(0x0), FLOAT(118.76699829101562), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(64.63800048828125), UNDEF(0x0), FLOAT(-23.125999450683594), UNDEF(0x0), FLOAT(-314.8428955078125), UNDEF(0x0), FLOAT(84.64898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E[#70s10]#M_0#B_0>', UNDEF(0x0), "We'll remain on standby here. If you need supplies,", UNDEF(0x0), INT(10), UNDEF(0x0), "please don't hesitate to ask.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'And if the need calls for it, I ask that you summon us.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "If anything were to happen to you, Father, I don't", UNDEF(0x0), INT(10), UNDEF(0x0), "know that we'd be able to face Sister Ries.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0><K>', UNDEF(0x0), "I'll keep that in mind.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.04498291015625), UNDEF(0x0), FLOAT(-21.792999267578125), UNDEF(0x0), FLOAT(-314.2689208984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.6399993896484375), UNDEF(0x0), FLOAT(-106.27999877929688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.746999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBye', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), 'Thanks for everything, you guys.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "I hope I'll be able to have your cooking again", UNDEF(0x0), INT(10), UNDEF(0x0), 'someday!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(67.8489990234375), UNDEF(0x0), FLOAT(-21.81499481201172), UNDEF(0x0), FLOAT(-314.448974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.559999465942383), UNDEF(0x0), FLOAT(113.239990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.554999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7249999046325684), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E[PPPPPPP4]#M_0#B_0>', UNDEF(0x0), 'I hope so, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E[#70s10]#M_0#B_0>', UNDEF(0x0), 'Aidios be with you... And may the souls of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'departed rest in peace.', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_17_01

    CallFunction("EVENT_BEGIN", [INT(842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(99.56399536132812), FLOAT(39.00799560546875), FLOAT(-251.8299560546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(59.218994140625), FLOAT(9.397998809814453), FLOAT(-301.2589111328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3b18'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_3b18_01'])
    CallFunction("portrait_create_layout", [INT(20), 'layout/ev_directing.lay'])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(6201), '', '', INT(0)])
    CallFunction("chr_create", [INT(6200), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vplane060', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6201), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6200), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), or1(INT(8), INT(16))])
    CallFunction("MAPOBJ_DISABLE", ['vplane060'])
    CallFunction("portrait_play_layout_anime", [INT(20), 'open', FLOAT(3.0)])
    CallFunction("chr_set_flag", [INT(17), INT(8)])
    CallFunction("chr_set_flag", [INT(18), INT(8)])
    CallFunction("chr_set_flag", [INT(23), INT(8)])
    CallFunction("chr_set_flag", [INT(24), INT(8)])
    CallFunction("chr_set_flag", [INT(173), INT(8)])
    CallFunction("chr_set_flag", [INT(6201), INT(8)])
    CallFunction("chr_set_flag", [INT(6200), INT(8)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEvKeyboardSit', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvKeyboardSit', INT(0), FLOAT(1.0299997329711914)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(6200), FLOAT(0.2999999523162842), INT(1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvHuanLoop', INT(0)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_play_animeclip", [INT(40551), 'fly', INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(64.64999389648438), FLOAT(13.0), FLOAT(-254.177978515625), FLOAT(224.156005859375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(65.28900146484375), FLOAT(13.0), FLOAT(-254.1209716796875), FLOAT(224.156005859375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(64.69400024414062), FLOAT(13.0), FLOAT(-255.29498291015625), FLOAT(225.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(66.00497436523438), FLOAT(13.0), FLOAT(-254.94598388671875), FLOAT(224.156005859375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(65.72998046875), FLOAT(13.0), FLOAT(-255.7249755859375), FLOAT(224.156005859375)])
    CallFunction("chr_set_pos", [INT(6201), FLOAT(59.084991455078125), FLOAT(10.56399917602539), FLOAT(-257.35791015625), FLOAT(240.0)])
    CallFunction("chr_set_pos", [INT(6200), FLOAT(62.457000732421875), FLOAT(10.538997650146484), FLOAT(-260.81494140625), FLOAT(210.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(102.864990234375), FLOAT(44.235992431640625), FLOAT(-240.375), FLOAT(197.99298095703125)])
    CallFunction("OBJ_SET_POS", ['e45isu02', FLOAT(2.255000114440918), FLOAT(-1.5), FLOAT(-12.859996795654297), FLOAT(165.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(6201), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(6201), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(6201), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(6200), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(6200), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("PTRT_SHOW", [INT(0), INT(0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("portrait_set_color", [INT(0), INT(0), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_chapter_name_visual", [INT(0), 'vis3_4035', FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_set_color", [INT(0), INT(1), INT(1), INT(1), INT(0), INT(0)])
    CallFunction("PTRT_ERASE", [INT(0), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(41210)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(95.13800048828125), FLOAT(27.69300079345703), FLOAT(-267.0849609375), INT(5), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(66.63998413085938), FLOAT(16.500999450683594), FLOAT(-292.3330078125), INT(5), INT(2), INT(-1)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(81.44497680664062), FLOAT(-17.449996948242188), FLOAT(-306.3289794921875), FLOAT(6.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(42177), FLOAT(-12.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42119), FLOAT(-12.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41613), FLOAT(-9.0), INT(2), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'landing_out_anime', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(42057), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("sound_stop_se", [INT(41613), INT(1)])
    CallFunction("sound_stop_se", [INT(42057), INT(1)])
    CallFunction("sound_stop_se", [INT(42177), INT(1)])
    CallFunction("sound_stop_se", [INT(42119), INT(1)])
    CallFunction("sound_play_se", [INT(41465), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41536), FLOAT(-3.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_flag", [INT(40551), INT(2)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(42181), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(6201), INT(15), INT(14), '<#E_2#M_2#B_0>', '...Chegamos ao nosso destino. Estabilizadores', INT(10), 'todos verdes.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6200), INT(15), INT(14), '<#E_2#M_2#B_0>', 'Calculando qualidade do ambiente externo. Tripulação,', INT(10), 'garantam que nossos convidados não saiam do veículo.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(60.57798767089844), FLOAT(11.452999114990234), FLOAT(-259.305908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(58.27198791503906), FLOAT(11.46500015258789), FLOAT(-256.7569580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(60.641998291015625), FLOAT(11.453998565673828), FLOAT(-259.2459716796875), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(58.25), FLOAT(11.46500015258789), FLOAT(-256.7779541015625), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(42000), FLOAT(-5.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42000), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(64.8179931640625), FLOAT(14.105998992919922), FLOAT(-255.1300048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(62.85499572753906), FLOAT(13.553997039794922), FLOAT(-256.6099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.74398803710938), FLOAT(14.022998809814453), FLOAT(-255.2139892578125), INT(15), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(62.54399108886719), FLOAT(13.413997650146484), FLOAT(-256.701904296875), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(6200), INT(15), INT(14), '<#E_0#M_0#B_0>', 'Iniciando cálculos dos componentes atmosféricos.', INT(10), 'Conteúdo de oxigênio em valores padrão.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6201), INT(15), INT(14), '<#E_0#M_0#B_0>', 'Medindo níveis de radiação na área. Amostras de solo', INT(10), 'coletadas...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_reset_flag", [INT(40551), INT(2)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(81.56097412109375), FLOAT(-17.61199951171875), FLOAT(-305.971923828125), FLOAT(197.7569580078125)])
    CallFunction("chr_look_reset", [INT(17), INT(0)])
    CallFunction("chr_look_reset", [INT(18), INT(0)])
    CallFunction("chr_look_reset", [INT(23), INT(0)])
    CallFunction("chr_look_reset", [INT(24), INT(0)])
    CallFunction("chr_look_reset", [INT(173), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(80.64498901367188), FLOAT(-21.277000427246094), FLOAT(-308.6658935546875), FLOAT(197.220947265625)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(6200), INT(15), INT(14), '<#E_2#M_2#B_0>', 'Níveis de radiação dentro da faixa aceitável.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6201), INT(15), INT(14), '<#E_2#M_2#B_0>', 'Padre Kevin, você tem permissão para desembarcar.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42181), FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_follow_chr", [INT(17), FLOAT(0.0), FLOAT(0.0), FLOAT(0.04999999701976776), 'Head', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(17), FLOAT(10.87099838256836), FLOAT(0.29399991035461426), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.11299997568130493), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("screen_blur_set_camera", [INT(200), FLOAT(0.8999998569488525), FLOAT(5.0), FLOAT(10.0), INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(42057), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_play_animeclip", [INT(40551), 'hatch_open_anime', INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40551), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-10.0), INT(1)])
    CallFunction("camera_rotate_chr", [INT(17), FLOAT(22.870994567871094), FLOAT(359.85400390625), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', FLOAT(1.5), INT(41536), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.EvTimingStopSE_01', FLOAT(1.5), INT(42057), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), INT(15), INT(14), '<#E_0#M_0#B_0>', 'S...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), INT(15), INT(14), '<#E_0#M_0#B_0>', 'Fiquem atentos, só por precaução.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(3)])
    CallFunction("chr_move_to", [INT(17), FLOAT(79.32699584960938), FLOAT(-23.496994018554688), FLOAT(-312.9169921875), multiply(FLOAT(1.0), FLOAT(0.6999998092651367)), INT(1), INT(67108864)])
    Command("SetAnimation", [INT(17), INT(2), 'AniWalk', FLOAT(0.5999999046325684)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(17), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvFootSE_06', FLOAT(-3.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(3.5)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("camera_rotate_chr", [INT(17), FLOAT(-3.809000015258789), FLOAT(56.98399353027344), FLOAT(-0.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(300.0), FLOAT(3.0), INT(3)])
    CallFunction("chr_wait_move", [INT(17)])
    CallFunction("sound_play_se", [INT(41103), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("SOUND_PLAY_BGM", [INT(5008), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(75.30398559570312), FLOAT(-14.407997131347656), FLOAT(-324.1939697265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(110.9019775390625), FLOAT(-11.38699722290039), FLOAT(-351.56494140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(73.15399169921875), FLOAT(-11.480998992919922), FLOAT(-326.8839111328125), INT(7), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(110.69497680664062), FLOAT(-10.930999755859375), FLOAT(-351.81298828125), INT(7), INT(2), INT(-1)])
    CallFunction("screen_blur_end", [INT(0), INT(0)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#L_0#G[5]#M[H]#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[5]#M[H]#B_0'])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_reset_flag", [INT(17), INT(8)])
    CallFunction("chr_reset_flag", [INT(18), INT(8)])
    CallFunction("chr_reset_flag", [INT(23), INT(8)])
    CallFunction("chr_reset_flag", [INT(24), INT(8)])
    CallFunction("chr_reset_flag", [INT(173), INT(8)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(76.77499389648438), FLOAT(-23.384994506835938), FLOAT(-313.427978515625), FLOAT(266.8189697265625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(77.41799926757812), FLOAT(-23.40399932861328), FLOAT(-312.864990234375), FLOAT(266.8189697265625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(79.18399047851562), FLOAT(-23.493995666503906), FLOAT(-313.0928955078125), FLOAT(266.8189697265625)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(78.59500122070312), FLOAT(-23.48199462890625), FLOAT(-313.822998046875), FLOAT(266.8189697265625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(77.66598510742188), FLOAT(-23.444000244140625), FLOAT(-314.1099853515625), FLOAT(266.8189697265625)])
    CallFunction("chr_move_to", [INT(17), FLOAT(64.26998901367188), FLOAT(-22.795997619628906), FLOAT(-314.1229248046875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(64.55499267578125), FLOAT(-22.797996520996094), FLOAT(-313.5799560546875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(65.98699951171875), FLOAT(-22.871994018554688), FLOAT(-313.826904296875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(65.35198974609375), FLOAT(-22.857994079589844), FLOAT(-314.5589599609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(64.65399169921875), FLOAT(-22.83099365234375), FLOAT(-314.8330078125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(17), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(18), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(23), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(24), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(173), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_126"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_126")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_127"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_127")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_128"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(23), LoadResult(0)])

    Label("Loc_128")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_129"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(24), LoadResult(0)])

    Label("Loc_129")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_130"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_130")

    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(23.072998046875), FLOAT(-16.480995178222656), FLOAT(-259.10693359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(28.76099395751953), FLOAT(-13.449996948242188), FLOAT(-294.60400390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(24.294998168945312), FLOAT(-16.9739990234375), FLOAT(-258.9649658203125), INT(5), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(28.508995056152344), FLOAT(-13.27199935913086), FLOAT(-296.6549072265625), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(150.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(64.2659912109375), FLOAT(-23.097000122070312), FLOAT(-314.1339111328125), FLOAT(266.802978515625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(64.52499389648438), FLOAT(-23.093994140625), FLOAT(-313.365966796875), FLOAT(266.7879638671875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(65.5479736328125), FLOAT(-23.19300079345703), FLOAT(-314.951904296875), FLOAT(266.79296875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(65.19497680664062), FLOAT(-23.147994995117188), FLOAT(-314.10498046875), FLOAT(266.781982421875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(64.64599609375), FLOAT(-23.138999938964844), FLOAT(-314.927001953125), FLOAT(266.7760009765625)])
    CallFunction("chr_look_dir", [INT(17), INT(15), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(18), INT(15), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(23), INT(10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(24), INT(10), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(173), INT(15), INT(0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_effect_coordinate", [INT(200), INT(750), FLOAT(2.0)])
    Command("Cmd_text_0D", [multiply(INT(500), FLOAT(0.5)), '12 de Julho, 10:32'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-78.23699951171875), FLOAT(-13.949996948242188), FLOAT(-360.3280029296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-63.761993408203125), FLOAT(-14.073997497558594), FLOAT(-365.616943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-78.34100341796875), FLOAT(-13.837997436523438), FLOAT(-360.6239013671875), INT(3), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-63.36199951171875), FLOAT(-14.02499771118164), FLOAT(-365.741943359375), INT(3), INT(0), INT(-1)])
    CallFunction("chr_set_flag", [INT(17), INT(16)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("game_unlock_timely_words", [INT(155)])
    CallFunction("game_unlock_timely_words", [INT(157)])
    CallFunction("mes_effect_coordinate", [INT(200), INT(750), FLOAT(2.0)])
    Command("Cmd_text_0D", [multiply(INT(500), FLOAT(0.5)), 'A República, Região Nordeste, Condado de Vichy', INT(10), 'A Antiga Vila Creil, Antigo Local da Velha Estrada'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.21798706054688), FLOAT(-21.910995483398438), FLOAT(-312.85498046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.125), FLOAT(-117.69400024414062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.711999893188477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(26.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.987998962402344), FLOAT(5.69999885559082), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(5.69999885559082), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("portrait_play_layout_anime", [INT(20), 'end', FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(64.46697998046875), FLOAT(-21.745994567871094), FLOAT(-313.948974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.444999694824219), FLOAT(130.0260009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9489998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_reset_flag", [INT(17), INT(16)])
    CallFunction("chr_reset_flag", [INT(18), INT(16)])
    CallFunction("chr_reset_flag", [INT(23), INT(16)])
    CallFunction("chr_reset_flag", [INT(173), INT(16)])
    CallFunction("chr_reset_flag", [INT(24), INT(16)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_set_auto", [INT(0)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', INT(11), INT(37978), 'Isso tudo apenas... parece tão irreal...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-25.336997985839844), FLOAT(-14.015998840332031), FLOAT(-355.2109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.2849999666213989), FLOAT(-87.2139892578125), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(16.844993591308594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.219993591308594), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_0#B_0>', INT(11), INT(37979), 'É... Difícil acreditar que essa costumava ser a estrada', INT(10), 'para Creil.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(64.947998046875), subtract(FLOAT(-21.52899932861328), FLOAT(0.2999999523162842)), FLOAT(-314.8509521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.404998779296875), FLOAT(61.18598937988281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', INT(11), INT(37980), 'Lembro da gente andando nela também. E da Nadia dizendo', INT(10), 'que parecia que estávamos indo fazer um piquenique.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', INT(11), INT(37981), 'É verdade. Vocês realmente vieram aqui dois anos', INT(10), 'atrás, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', INT(11), INT(37982), 'Viemos sim. Depois que a poeira do incidente da Torre', INT(10), 'Retributiva baixou um pouco.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_face", [INT(24), '#E[#70s332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(24), INT(15), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(63.92298889160156), FLOAT(-20.967994689941406), FLOAT(-313.7159423828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(70.83099365234375), FLOAT(-21.14599609375), FLOAT(-310.85498046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(64.08297729492188), FLOAT(-21.357994079589844), FLOAT(-314.074951171875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(23), INT(15), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(2.1999998092651367)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.6999998092651367)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(310.5679931640625), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0><KR>', 'Só pra constar, nosso alvo está nas ruínas logo à frente.', INT(10), 'Foi pra lá ao raiar do dia, aparentemente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(24), FLOAT(217.94195556640625), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(135.322998046875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(173), FLOAT(100.85699462890625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(18), FLOAT(160.23394775390625), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E[#70s332]#M_2#B_0><KR>', 'Difícil dizer o que ela tá aprontando, mas acho seguro', INT(10), 'assumir que ela ainda não saiu.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0><KR>', 'Embora, mesmo se tivesse saído, o olho da santa e a Iscariot', INT(10), 'teriam sido alertados imediatamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(65.52499389648438), subtract(FLOAT(-21.43199920654297), FLOAT(0.2999999523162842)), FLOAT(-314.9359130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.8789999485015869), FLOAT(137.9229736328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.602999687194824), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(23), INT(17), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', '...Certo, pessoal. Vamos nessa?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(23), '<#E[#70s32]#M_2#B_0>', 'É hora de eu fazer meu trabalho — e hora de você', INT(10), 'cumprir sua promessa.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(64.37298583984375), subtract(FLOAT(-21.416000366210938), FLOAT(0.2999999523162842)), FLOAT(-313.7080078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.73699951171875), FLOAT(-10.21099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6929998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(17), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(17), '<#E[33333332]#M_2#B_0>', 'Sim. Vamos lá.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-7.079999923706055), FLOAT(-15.522998809814453), FLOAT(-344.31591796875), FLOAT(0.5)])
    CallFunction("chr_face", [INT(18), '#E[#70s3]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_2#B_0>', '...Tô sentindo algo estranho. Talvez um monstro?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(65.33099365234375), subtract(FLOAT(-21.462997436523438), FLOAT(0.2999999523162842)), FLOAT(-314.25390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.502998352050781), FLOAT(53.02899169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7880001068115234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(6200)])
    CallFunction("CHR_ERASE", [INT(6201)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_reset_flag", [INT(6200), INT(8)])
    CallFunction("chr_reset_flag", [INT(6201), INT(8)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_pos", [INT(6200), FLOAT(68.906982421875), FLOAT(-23.018997192382812), FLOAT(-314.0709228515625), FLOAT(263.31494140625)])
    CallFunction("chr_set_pos", [INT(6201), FLOAT(69.78097534179688), FLOAT(-23.074996948242188), FLOAT(-314.68701171875), FLOAT(264.7999267578125)])
    CallFunction("chr_face", [INT(173), '#E[#80s9]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E[#70s10]#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E[#80s32]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(173), '#E[1]#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(173), FLOAT(247.9429931640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(239.29595947265625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-7.079999923706055), FLOAT(-15.522998809814453), FLOAT(-344.31591796875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-7.079999923706055), FLOAT(-15.522998809814453), FLOAT(-344.31591796875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-7.079999923706055), FLOAT(-15.522998809814453), FLOAT(-344.31591796875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-7.079999923706055), FLOAT(-15.522998809814453), FLOAT(-344.31591796875), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', 'Estou recebendo um sinal lá da frente também... Tenho', INT(10), 'que dizer, isso me deixou um pouco curiosa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', 'Reforços dos nossos amigos, talvez? Ou', INT(10), 'quem sabe...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(68.2030029296875), subtract(FLOAT(-21.84099578857422), FLOAT(0.2999999523162842)), FLOAT(-314.8189697265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(64.73199462890625), subtract(FLOAT(-21.133995056152344), FLOAT(0.2999999523162842)), FLOAT(-314.6849365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(68.20498657226562), subtract(FLOAT(-21.71599578857422), FLOAT(0.2999999523162842)), FLOAT(-314.7119140625), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(6200)])
    CallFunction("CHR_SHOW", [INT(6201)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_face", [INT(6200), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6201), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(6200), INT(23), INT(0)])
    CallFunction("chr_look_chr", [INT(6201), INT(23), INT(0)])
    CallFunction("chr_move_to", [INT(6200), FLOAT(67.833984375), FLOAT(-23.2969970703125), FLOAT(-314.1968994140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6201), FLOAT(68.24899291992188), FLOAT(-23.339996337890625), FLOAT(-314.85498046875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(6200), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(6201), FLOAT(0.5), INT(0)])
    CallFunction("chr_wait_move", [INT(6200)])
    Command("Cmd_text_06", [INT(6200), '<#E_2#M_2#B_0>', 'Padre Kevin, pessoal. Por favor, se cuidem.'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(6200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(6200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(6200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(6200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(6200), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(59.459991455078125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(24), FLOAT(118.76699829101562), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(173), FLOAT(84.64898681640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(93.87799072265625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_turn_to", [INT(18), FLOAT(110.27297973632812), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(6200), INT(24), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(68.14498901367188), subtract(FLOAT(-21.53899383544922), FLOAT(0.2999999523162842)), FLOAT(-314.5360107421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.22299998998641968), FLOAT(101.54898071289062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.339999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(6200), INT(23), FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(64.28500366210938), FLOAT(-23.087997436523438), FLOAT(-313.9609375), FLOAT(93.87799072265625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(64.718994140625), FLOAT(-23.0989990234375), FLOAT(-313.43798828125), FLOAT(110.27297973632812)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(65.5479736328125), FLOAT(-23.195999145507812), FLOAT(-314.951904296875), FLOAT(59.459991455078125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(65.19198608398438), FLOAT(-23.144996643066406), FLOAT(-314.222900390625), FLOAT(118.76699829101562)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(64.63800048828125), FLOAT(-23.125999450683594), FLOAT(-314.8428955078125), FLOAT(84.64898681640625)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(6200), '<#E[#70s10]#M_0#B_0>', 'Ficaremos de prontidão aqui. Se precisarem de suprimentos,', INT(10), 'por favor, não hesitem em pedir.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(6201)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(6201), '<#E[1]#M_0#B_0>', 'E se a necessidade surgir, peço que nos chamem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6201), '<#E_8#M_0#B_0>', 'Se algo acontecesse com você, Padre, não sei', INT(10), 'se conseguiríamos encarar a Irmã Ries.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0><K>', 'Vou ter isso em mente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(65.04498291015625), FLOAT(-21.792999267578125), FLOAT(-314.2689208984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.6399993896484375), FLOAT(-106.27999877929688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.746999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBye', INT(-1), INT(1), INT(64)])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_0#B_0>', 'Obrigado por tudo, pessoal.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(173), '<#E[5]#M_0#B_0>', 'Espero poder comer a comida de vocês de novo', INT(10), 'algum dia!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(67.8489990234375), FLOAT(-21.81499481201172), FLOAT(-314.448974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.559999465942383), FLOAT(113.239990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.554999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7249999046325684), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(6201), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(6200), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6201), INT(173), FLOAT(0.5)])
    CallFunction("CHR_HEAD_YES", [INT(6200), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(6200), '<#E[PPPPPPP4]#M_0#B_0>', 'Eu também espero.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6201), INT(23), FLOAT(0.5)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(6201), '<#E[#70s10]#M_0#B_0>', 'Aidios esteja com vocês... E que as almas dos', INT(10), 'falecidos descansem em paz.'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(6201), '#E[1]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(6201), INT(-15), INT(0), FLOAT(0.5)])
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
#original file addr: 0x261b7
    set_current_function("EV_03B_17_01_END")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['vplane060', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.PartyRest', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(36736), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(36728), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(36733), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_03C_03_SetUpadate_ZIN', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_03C_03_SetUpadate_RIXIA', UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(65.5479736328125), UNDEF(0x0), FLOAT(-23.194000244140625), UNDEF(0x0), FLOAT(-314.951904296875), UNDEF(0x0), FLOAT(250.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.399999618530273), UNDEF(0x0), FLOAT(250.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_17_01_END

    CallFunction("MAPOBJ_ENABLE", ['vplane060'])
    CallFunctionFromAnotherScript("system", "PartyRest", [])
    CallFunction("flag", [INT(36736)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36728)])
    AssignVar("VAR_1", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(36733)])
    JumpWhenFalse("Loc_124", or2(TopVar("VAR_0"), or3(TopVar("VAR_1"), isfalse(LoadResult(0)))))
    CallFunctionFromAnotherScript("system2", "ED9_3_03C_03_SetUpadate_ZIN", [])
    CallFunctionFromAnotherScript("system2", "ED9_3_03C_03_SetUpadate_RIXIA", [])

    Label("Loc_124")

    CallFunction("party_change", [INT(2)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(65.5479736328125), FLOAT(-23.194000244140625), FLOAT(-314.951904296875), FLOAT(250.0)])
    CallFunction("camera_rotate", [FLOAT(5.399999618530273), FLOAT(250.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x262d4
    set_current_function("EV_03B_18_00_TURN_LUCREZIA")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(44.27198791503906), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_00_TURN_LUCREZIA

    CallFunction("chr_turn_to", [INT(65534), FLOAT(44.27198791503906), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(65534), INT(23), FLOAT(0.7999999523162842)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvUdegumiF', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2637a
    set_current_function("EV_03B_18_00_TURN_RIXIA")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(350.260009765625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions EV_03B_18_00_TURN_RIXIA

    CallFunction("chr_turn_to", [INT(65534), FLOAT(350.260009765625), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(65534), INT(23), FLOAT(0.7999999523162842)])
    CallFunction("chr_wait_turn", [INT(65534)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x263ed
    set_current_function("EV_03B_18_00_TURN_ZITA")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(28.160995483398438), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_00_TURN_ZITA

    CallFunction("chr_turn_to", [INT(65534), FLOAT(28.160995483398438), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(65534), INT(23), FLOAT(0.7999999523162842)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvRyoteMae', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26493
    set_current_function("EV_03B_18_00_TURN_ASHEN")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(349.6439208984375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_00_TURN_ASHEN

    CallFunction("chr_turn_to", [INT(65534), FLOAT(349.6439208984375), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(65534), INT(23), FLOAT(0.7999999523162842)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvTekosi', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26539
    set_current_function("EV_03B_18_00_LOOK_KEVIN")
    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions EV_03B_18_00_LOOK_KEVIN

    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(121), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(12612), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(138), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(183), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2662f
    set_current_function("EV_03B_18_00")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(843), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.0989990234375), UNDEF(0x0), FLOAT(-9.599998474121094), UNDEF(0x0), FLOAT(-409.43994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.909000396728516), UNDEF(0x0), FLOAT(-173.6669921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.675999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3b19', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_3b20', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'svis3_3b20_01', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'svis3_3b21', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'svis3_3b21_01', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'svis3_3b22', UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3chapter03b__51a', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3chapter03b__51b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3chapter03b__52a', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/ev3chapter03b__52b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr9990', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-362.0509033203125), UNDEF(0x0), FLOAT(-10.92300033569336), UNDEF(0x0), FLOAT(-401.302978515625), UNDEF(0x0), FLOAT(186.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-362.6329345703125), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-401.9749755859375), UNDEF(0x0), FLOAT(184.79998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-363.2550048828125), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-402.760009765625), UNDEF(0x0), FLOAT(182.2659912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.7340087890625), UNDEF(0x0), FLOAT(-10.917999267578125), UNDEF(0x0), FLOAT(-401.43798828125), UNDEF(0x0), FLOAT(185.71099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-361.3280029296875), UNDEF(0x0), FLOAT(-10.913997650146484), UNDEF(0x0), FLOAT(-402.8739013671875), UNDEF(0x0), FLOAT(190.59295654296875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-363.9779052734375), UNDEF(0x0), FLOAT(-10.840999603271484), UNDEF(0x0), FLOAT(-412.198974609375), UNDEF(0x0), FLOAT(107.1829833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-363.1319580078125), UNDEF(0x0), FLOAT(-10.866996765136719), UNDEF(0x0), FLOAT(-413.208984375), UNDEF(0x0), FLOAT(326.492919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-362.708984375), UNDEF(0x0), FLOAT(-10.89999771118164), UNDEF(0x0), FLOAT(-417.4219970703125), UNDEF(0x0), FLOAT(30.73999786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-361.375), UNDEF(0x0), FLOAT(-10.87399673461914), UNDEF(0x0), FLOAT(-416.9259033203125), UNDEF(0x0), FLOAT(306.992919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(138), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-366.7109375), UNDEF(0x0), FLOAT(-10.847000122070312), UNDEF(0x0), FLOAT(-414.3909912109375), UNDEF(0x0), FLOAT(50.33000183105469), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-366.02294921875), UNDEF(0x0), FLOAT(-10.888999938964844), UNDEF(0x0), FLOAT(-414.9208984375), UNDEF(0x0), FLOAT(354.718994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(183), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(12612), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-364.7919921875), UNDEF(0x0), FLOAT(-10.852996826171875), UNDEF(0x0), FLOAT(-412.4559326171875), UNDEF(0x0), FLOAT(101.74600219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.4029541015625), UNDEF(0x0), FLOAT(-10.856998443603516), UNDEF(0x0), FLOAT(-412.7569580078125), UNDEF(0x0), FLOAT(283.929931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-363.5159912109375), UNDEF(0x0), FLOAT(-10.604999542236328), UNDEF(0x0), FLOAT(-412.6219482421875), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-362.2469482421875), UNDEF(0x0), FLOAT(-10.452999114990234), UNDEF(0x0), FLOAT(-403.4259033203125), UNDEF(0x0), FLOAT(185.95196533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-362.27294921875), UNDEF(0x0), FLOAT(-10.92300033569336), UNDEF(0x0), FLOAT(-403.4229736328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.3369140625), UNDEF(0x0), FLOAT(-10.647998809814453), UNDEF(0x0), FLOAT(-404.5079345703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.281000137329102), UNDEF(0x0), FLOAT(164.80499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.048999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.56591796875), UNDEF(0x0), FLOAT(-10.602996826171875), UNDEF(0x0), FLOAT(-404.555908203125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.540998458862305), UNDEF(0x0), FLOAT(171.36798095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.052999496459961), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.09999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(41210), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_00_TURN_LUCREZIA', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_00_TURN_RIXIA', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.864990234375), UNDEF(0x0), FLOAT(-9.73699951171875), UNDEF(0x0), FLOAT(-412.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.535999298095703), UNDEF(0x0), FLOAT(165.50897216796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.439999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(70), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'EV_03B_18_00_LOOK_KEVIN', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_00_TURN_ZITA', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_00_TURN_ASHEN', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_4#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37983), UNDEF(0x0), 'Princess Zita and Ashen...?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37984), UNDEF(0x0), 'Right alongside the Golden Butterfly, too...', UNDEF(0x0), INT(10), UNDEF(0x0), 'And RX?!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.4189453125), UNDEF(0x0), FLOAT(-9.46999740600586), UNDEF(0x0), FLOAT(-412.6510009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7199997901916504), UNDEF(0x0), FLOAT(-155.448974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.250999927520752), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), 'Yin', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37985), UNDEF(0x0), "Nadia, Swin. I see you've finally made it.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.843994140625), UNDEF(0x0), FLOAT(-9.46999740600586), UNDEF(0x0), FLOAT(-412.0079345703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.046999931335449), UNDEF(0x0), FLOAT(161.5489501953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4169998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37986), UNDEF(0x0), "As expected of the renowned Iscariot. Though I'm", UNDEF(0x0), INT(10), UNDEF(0x0), "guessing your Stigma and the saint's eye played a part", UNDEF(0x0), INT(10), UNDEF(0x0), 'in things as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37987), UNDEF(0x0), 'As did Sir Rufus and Lady Lapis, I imagine.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.2760009765625), UNDEF(0x0), FLOAT(-9.314998626708984), UNDEF(0x0), FLOAT(-403.5599365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.000999450683594), UNDEF(0x0), FLOAT(29.42699432373047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.315000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[9]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37988), UNDEF(0x0), 'Well, well. I had an inkling back in Tharbad...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37989), UNDEF(0x0), '...but when you toss Basel into the mix, turns out you', UNDEF(0x0), INT(10), UNDEF(0x0), "got a lot more folks working with you than I'd", UNDEF(0x0), INT(10), UNDEF(0x0), 'originally thought.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(12612), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.8189697265625), UNDEF(0x0), FLOAT(-9.534000396728516), UNDEF(0x0), FLOAT(-412.1820068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.015999995172023773), UNDEF(0x0), FLOAT(169.97796630859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4559998512268066), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.7469482421875), UNDEF(0x0), FLOAT(-9.534000396728516), UNDEF(0x0), FLOAT(-412.1829833984375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(25.763999938964844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37990), UNDEF(0x0), 'Lessee, we got Elsaim, Heiyue...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-366.2279052734375), UNDEF(0x0), FLOAT(-9.534000396728516), UNDEF(0x0), FLOAT(-414.823974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0989999771118164), UNDEF(0x0), FLOAT(21.00799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.189999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-366.1968994140625), UNDEF(0x0), FLOAT(-9.534000396728516), UNDEF(0x0), FLOAT(-414.8359375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37991), UNDEF(0x0), '...and, wow, even Lila from Liberl?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Damn, long time no see.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-366.5509033203125), UNDEF(0x0), FLOAT(-9.574996948242188), UNDEF(0x0), FLOAT(-414.2659912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.500999450683594), UNDEF(0x0), FLOAT(156.18597412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6710000038146973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), 'Lila', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12612), UNDEF(0x0), '<#E[9#300w8[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37992), UNDEF(0x0), 'Indeed. To clarify, I am acting as a representative of', UNDEF(0x0), INT(10), UNDEF(0x0), 'the West Zemuria Tech Union.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(183), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37993), UNDEF(0x0), 'And Mint is here as a member of the tech union', UNDEF(0x0), INT(10), UNDEF(0x0), 'as well, then? Rather than a Thors representative,', UNDEF(0x0), INT(10), UNDEF(0x0), 'I assume.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37994), UNDEF(0x0), 'When last we met, I requested your services regarding', UNDEF(0x0), INT(10), UNDEF(0x0), 'my Helmord during the Retributive Tower incident.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37995), UNDEF(0x0), 'Back when I put the finishing touches on it in the', UNDEF(0x0), INT(10), UNDEF(0x0), "Arseille II's hold, right?", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-366.6649169921875), UNDEF(0x0), FLOAT(-9.541000366210938), UNDEF(0x0), FLOAT(-414.2979736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.5), UNDEF(0x0), FLOAT(-130.4429931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(183), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(183), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(183), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37996), UNDEF(0x0), 'Was pretty confident in how I boosted its output,', UNDEF(0x0), INT(10), UNDEF(0x0), 'but, uh, I know I kinda botched the settings a bit.', UNDEF(0x0), INT(10), UNDEF(0x0), "You didn't get too hurt, did you?", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37997), UNDEF(0x0), 'I made it out fine enough. The output display simply', UNDEF(0x0), INT(10), UNDEF(0x0), "happened to be reversed—nothing I couldn't fix", UNDEF(0x0), INT(10), UNDEF(0x0), 'manually.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37998), UNDEF(0x0), 'Fortunately, Professor Schmidt and Instructor', UNDEF(0x0), INT(10), UNDEF(0x0), 'Makarov managed to warn me of the issue ahead', UNDEF(0x0), INT(10), UNDEF(0x0), 'of time.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37999), UNDEF(0x0), 'Well, glad to hear it. ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E[E]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38000), UNDEF(0x0), 'Ah! And you three must be Swin, Nanners, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Lappie!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaa', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38001), UNDEF(0x0), 'We never got a chance to meet two years ago, did we?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Well, nice to finally make your acquaintance! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.0069580078125), UNDEF(0x0), FLOAT(-9.612998962402344), UNDEF(0x0), FLOAT(-402.7899169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.983999252319336), UNDEF(0x0), FLOAT(-9.423999786376953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4719996452331543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaaEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38002), UNDEF(0x0), "Y-Yeah, likewise... We've heard a lot about you,", UNDEF(0x0), INT(10), UNDEF(0x0), 'actually.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L[6]#G[4]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38003), UNDEF(0x0), "...'Nanners,' huh? I guess it's fine, but personally,", UNDEF(0x0), INT(10), UNDEF(0x0), 'I could do better.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.35595703125), UNDEF(0x0), FLOAT(-9.680000305175781), UNDEF(0x0), FLOAT(-402.93798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.3489990234375), UNDEF(0x0), FLOAT(-2.060999870300293), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1079998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38004), UNDEF(0x0), "Hmph. Nice to meet you and all, but I don't", UNDEF(0x0), INT(10), UNDEF(0x0), 'appreciate being given such an artless nickname.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38005), UNDEF(0x0), 'Oh, I think I have a lollipop on me.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Want one, Lappie?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6499998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[5]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvInori', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38006), UNDEF(0x0), '<S5>Of course I do!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.3499755859375), UNDEF(0x0), FLOAT(-9.333000183105469), UNDEF(0x0), FLOAT(-403.64599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.201000213623047), UNDEF(0x0), FLOAT(34.65899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-361.64697265625), UNDEF(0x0), FLOAT(-10.900997161865234), UNDEF(0x0), FLOAT(-416.8590087890625), UNDEF(0x0), FLOAT(30.73999786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-360.77099609375), UNDEF(0x0), FLOAT(-10.875999450683594), UNDEF(0x0), FLOAT(-416.44091796875), UNDEF(0x0), FLOAT(306.992919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[9]#M_0#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_4#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(183), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38007), UNDEF(0x0), 'I heard all about what went down in Basel, by the', UNDEF(0x0), INT(10), UNDEF(0x0), "way. You're quite the talented young lady.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38008), UNDEF(0x0), "Please, that was nothing! Oh, and it's nice to meet", UNDEF(0x0), INT(10), UNDEF(0x0), 'you, too, Mr. Onion Ham.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L[7]#G[4]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38009), UNDEF(0x0), "<S5>It's Kevin Graham! Kevin! Graham!", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.1658935546875), UNDEF(0x0), FLOAT(-9.606998443603516), UNDEF(0x0), FLOAT(-417.2509765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09299999475479126), UNDEF(0x0), FLOAT(-2.6459999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5749998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.251953125), UNDEF(0x0), FLOAT(-9.606998443603516), UNDEF(0x0), FLOAT(-417.27099609375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvInoriEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[5]#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_0#G[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38010), UNDEF(0x0), 'Anyway, I see we have Marielle with us as well.', UNDEF(0x0), INT(10), UNDEF(0x0), 'And the ever-infamous Salvatore Gotti.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L[1]#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.2779541015625), UNDEF(0x0), FLOAT(-9.292999267578125), UNDEF(0x0), FLOAT(-403.52392578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.397998809814453), UNDEF(0x0), FLOAT(-32.68699645996094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1419997215270996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(327.4609375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L[1]#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L[6]#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38011), UNDEF(0x0), 'Thought you two were decent folks. But then I find', UNDEF(0x0), INT(10), UNDEF(0x0), 'you in a place like this?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38012), UNDEF(0x0), 'W-Well...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38013), UNDEF(0x0), "That stings... Look, I'm just one of the people", UNDEF(0x0), INT(10), UNDEF(0x0), 'involved with the Creil Restoration Foundation.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.126953125), UNDEF(0x0), FLOAT(-9.418998718261719), UNDEF(0x0), FLOAT(-416.658935546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.901998519897461), UNDEF(0x0), FLOAT(-149.51495361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.11199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38014), UNDEF(0x0), 'I came here as soon as I got permission to do some', UNDEF(0x0), INT(10), UNDEF(0x0), 'location hunting in the village ruins.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38015), UNDEF(0x0), 'Just trying to get close to the feelings of regret and', UNDEF(0x0), INT(10), UNDEF(0x0), 'grief that remain in this place...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38016), UNDEF(0x0), "I know this isn't the sort of place to be taken lightly...", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38017), UNDEF(0x0), '...but because I know that something major is going', UNDEF(0x0), INT(10), UNDEF(0x0), 'to happen here, and soon—', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMiru', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L[1]#G[5]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.56494140625), UNDEF(0x0), FLOAT(-9.528999328613281), UNDEF(0x0), FLOAT(-416.6129150390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.591999053955078), UNDEF(0x0), FLOAT(-172.2030029296875), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.931999921798706), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.4869384765625), UNDEF(0x0), FLOAT(-10.914997100830078), UNDEF(0x0), FLOAT(-401.2939453125), UNDEF(0x0), FLOAT(185.71099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L[1#300w0[autoL0]]#G[5#300w1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38018), UNDEF(0x0), 'I just wanted to see this place with my own two eyes.', UNDEF(0x0), INT(10), UNDEF(0x0), 'The place where Dingo died. And I wanted to', UNDEF(0x0), INT(10), UNDEF(0x0), 'experience what he felt in his final moments...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38019), UNDEF(0x0), 'Marielle...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38020), UNDEF(0x0), 'So you came here as his—no, as a reporter yourself,', UNDEF(0x0), INT(10), UNDEF(0x0), 'huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38021), UNDEF(0x0), 'You really are a tough cookie, Marielle.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.2869873046875), UNDEF(0x0), FLOAT(-9.405998229980469), UNDEF(0x0), FLOAT(-403.636962890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.15799999237060547), UNDEF(0x0), FLOAT(20.018997192382812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3189997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMiruEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[9]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38022), UNDEF(0x0), "Well, when you put it like that, there's not really", UNDEF(0x0), INT(10), UNDEF(0x0), 'much more I can say, is there?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.60693359375), UNDEF(0x0), FLOAT(-9.58599853515625), UNDEF(0x0), FLOAT(-413.4549560546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4629998207092285), UNDEF(0x0), FLOAT(7.403999328613281), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7189998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.5599365234375), UNDEF(0x0), FLOAT(-9.584999084472656), UNDEF(0x0), FLOAT(-413.4619140625), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-361.8409423828125), UNDEF(0x0), FLOAT(-10.884998321533203), UNDEF(0x0), FLOAT(-416.7459716796875), UNDEF(0x0), FLOAT(30.73999786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38023), UNDEF(0x0), 'But I bet you folks used that as an excuse to come', UNDEF(0x0), INT(10), UNDEF(0x0), 'along and set up this roadblock for us here.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38024), UNDEF(0x0), 'That is correct.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.72900390625), UNDEF(0x0), FLOAT(-9.437999725341797), UNDEF(0x0), FLOAT(-412.10595703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0019999993965029716), UNDEF(0x0), FLOAT(159.720947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6729998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.8619384765625), UNDEF(0x0), FLOAT(-9.437999725341797), UNDEF(0x0), FLOAT(-412.1539306640625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0019999993965029716), UNDEF(0x0), FLOAT(159.720947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6729998588562012), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.1439208984375), UNDEF(0x0), FLOAT(-10.855998992919922), UNDEF(0x0), FLOAT(-412.409912109375), UNDEF(0x0), FLOAT(7.399999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.033935546875), UNDEF(0x0), FLOAT(-10.859996795654297), UNDEF(0x0), FLOAT(-412.9539794921875), UNDEF(0x0), FLOAT(7.399999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E[1]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38025), UNDEF(0x0), "Seeing as the Republic's military has put this area on", UNDEF(0x0), INT(10), UNDEF(0x0), 'lockdown, we needed a bit of pretext for coming here.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38026), UNDEF(0x0), 'But as for Heiyue... A number of the victims here', UNDEF(0x0), INT(10), UNDEF(0x0), 'were from the East. And as such, we have the right', UNDEF(0x0), INT(10), UNDEF(0x0), 'to offer our condolences.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38027), UNDEF(0x0), 'For my own part, I have been working with both', UNDEF(0x0), INT(10), UNDEF(0x0), 'Director Gotti and Marielle to help them obtain', UNDEF(0x0), INT(10), UNDEF(0x0), 'whatever they need.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38028), UNDEF(0x0), "And that's in addition to making sure the woman our", UNDEF(0x0), INT(10), UNDEF(0x0), 'country owes its continued well-being to remains safe', UNDEF(0x0), INT(10), UNDEF(0x0), 'and sound.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.888916015625), UNDEF(0x0), FLOAT(-9.479999542236328), UNDEF(0x0), FLOAT(-412.2459716796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4079999923706055), UNDEF(0x0), FLOAT(104.54598999023438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5679998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-362.9439697265625), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-401.8619384765625), UNDEF(0x0), FLOAT(181.6939697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-363.742919921875), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-402.740966796875), UNDEF(0x0), FLOAT(175.2030029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-362.2469482421875), UNDEF(0x0), FLOAT(-10.92300033569336), UNDEF(0x0), FLOAT(-403.427001953125), UNDEF(0x0), FLOAT(185.95196533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.4869384765625), UNDEF(0x0), FLOAT(-10.916000366210938), UNDEF(0x0), FLOAT(-401.2939453125), UNDEF(0x0), FLOAT(191.322998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-360.919921875), UNDEF(0x0), FLOAT(-10.913997650146484), UNDEF(0x0), FLOAT(-402.949951171875), UNDEF(0x0), FLOAT(197.86700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38029), UNDEF(0x0), 'Fortunately, to aid us in these endeavors, we managed', UNDEF(0x0), INT(10), UNDEF(0x0), 'to procure the assistance of a few others along the', UNDEF(0x0), INT(10), UNDEF(0x0), 'way—these two women included.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.19189453125), UNDEF(0x0), FLOAT(-9.77199935913086), UNDEF(0x0), FLOAT(-410.326904296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4489998817443848), UNDEF(0x0), FLOAT(9.288997650146484), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8619999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.25390625), UNDEF(0x0), FLOAT(-9.715999603271484), UNDEF(0x0), FLOAT(-410.3179931640625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.28600001335144043), UNDEF(0x0), FLOAT(7.375999450683594), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.860999584197998), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-362.7769775390625), UNDEF(0x0), FLOAT(-10.920997619628906), UNDEF(0x0), FLOAT(-401.866943359375), UNDEF(0x0), FLOAT(181.6939697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-363.409912109375), UNDEF(0x0), FLOAT(-10.920997619628906), UNDEF(0x0), FLOAT(-402.7130126953125), UNDEF(0x0), FLOAT(175.2030029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-362.2469482421875), UNDEF(0x0), FLOAT(-10.92300033569336), UNDEF(0x0), FLOAT(-403.427001953125), UNDEF(0x0), FLOAT(185.95196533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.3349609375), UNDEF(0x0), FLOAT(-10.916000366210938), UNDEF(0x0), FLOAT(-401.2999267578125), UNDEF(0x0), FLOAT(191.322998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-361.0809326171875), UNDEF(0x0), FLOAT(-10.90999984741211), UNDEF(0x0), FLOAT(-402.89794921875), UNDEF(0x0), FLOAT(197.86700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-364.6708984375), UNDEF(0x0), FLOAT(-10.852996826171875), UNDEF(0x0), FLOAT(-411.3218994140625), UNDEF(0x0), FLOAT(34.50999450683594), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.2049560546875), UNDEF(0x0), FLOAT(-10.837997436523438), UNDEF(0x0), FLOAT(-411.4769287109375), UNDEF(0x0), FLOAT(350.1749267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-363.783935546875), UNDEF(0x0), FLOAT(-10.859996795654297), UNDEF(0x0), FLOAT(-410.659912109375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.64599609375), UNDEF(0x0), FLOAT(-10.86199951171875), UNDEF(0x0), FLOAT(-410.346923828125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.263916015625), UNDEF(0x0), FLOAT(-9.54800033569336), UNDEF(0x0), FLOAT(-402.7579345703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.8979997634887695), UNDEF(0x0), FLOAT(14.181999206542969), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0979995727539062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-362.388916015625), UNDEF(0x0), FLOAT(-10.868000030517578), UNDEF(0x0), FLOAT(-412.991943359375), UNDEF(0x0), FLOAT(339.9649658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-364.4169921875), UNDEF(0x0), FLOAT(-10.840999603271484), UNDEF(0x0), FLOAT(-412.1419677734375), UNDEF(0x0), FLOAT(17.25), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-363.6669921875), UNDEF(0x0), FLOAT(-10.862998962402344), UNDEF(0x0), FLOAT(-410.6739501953125), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.7178955078125), UNDEF(0x0), FLOAT(-10.86199951171875), UNDEF(0x0), FLOAT(-410.3380126953125), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38030), UNDEF(0x0), "Can't say I'm surprised.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38031), UNDEF(0x0), 'The site of an unspeakable tragedy, with another', UNDEF(0x0), INT(10), UNDEF(0x0), 'possibly just around the corner... It only makes sense', UNDEF(0x0), INT(10), UNDEF(0x0), "they'd be here.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38032), UNDEF(0x0), 'Nadia, Swin...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.3369140625), UNDEF(0x0), FLOAT(-9.404998779296875), UNDEF(0x0), FLOAT(-404.5789794921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4979991912841797), UNDEF(0x0), FLOAT(176.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.057999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38033), UNDEF(0x0), 'This is simply the job I was hired for.', UNDEF(0x0), INT(10), UNDEF(0x0), 'My apologies, Kevin.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38034), UNDEF(0x0), "Personally, I don't wish to cross blades with you, but", UNDEF(0x0), INT(10), UNDEF(0x0), "I'm in a position where I'm unable to do otherwise.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.3709716796875), UNDEF(0x0), FLOAT(-9.319999694824219), UNDEF(0x0), FLOAT(-403.6658935546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.4449996948242188), UNDEF(0x0), FLOAT(37.71699523925781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4809999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38035), UNDEF(0x0), "No need to apologize. Just glad you've found a way to", UNDEF(0x0), INT(10), UNDEF(0x0), 'walk out in the light.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38036), UNDEF(0x0), "But as for why the society's No. III is here...", UNDEF(0x0), INT(10), UNDEF(0x0), "Honestly, I don't even wanna ask.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.802978515625), UNDEF(0x0), FLOAT(-9.504997253417969), UNDEF(0x0), FLOAT(-409.8939208984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(11.779998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9069995880126953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-362.5499267578125), UNDEF(0x0), FLOAT(-10.862998962402344), UNDEF(0x0), FLOAT(-412.9749755859375), UNDEF(0x0), FLOAT(339.9649658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_A#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38037), UNDEF(0x0), "And you're just standing there like we're meeting for", UNDEF(0x0), INT(10), UNDEF(0x0), 'a tea party.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38038), UNDEF(0x0), "You're acting independently at the moment, just like", UNDEF(0x0), INT(10), UNDEF(0x0), "the Direwolf, aren't you? It's rare to see you not", UNDEF(0x0), INT(10), UNDEF(0x0), 'working alongside the Oathbreaker.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38039), UNDEF(0x0), "I'm simply here keeping an eye on the president's", UNDEF(0x0), INT(10), UNDEF(0x0), 'plan.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38040), UNDEF(0x0), 'I suppose my primary objective is to uncover the aim', UNDEF(0x0), INT(10), UNDEF(0x0), "of the masked individuals' sponsor—which I intend", UNDEF(0x0), INT(10), UNDEF(0x0), 'to do.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.5269775390625), UNDEF(0x0), FLOAT(-9.379997253417969), UNDEF(0x0), FLOAT(-410.7119140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.12999999523162842), UNDEF(0x0), FLOAT(165.5489501953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8869996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(50), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianF', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38041), UNDEF(0x0), 'Although it seems both Campanella and Walter have', UNDEF(0x0), INT(10), UNDEF(0x0), 'managed to obtain front row seats to that show in', UNDEF(0x0), INT(10), UNDEF(0x0), 'particular.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38042), UNDEF(0x0), 'Nevertheless, just as I was wondering how I should go', UNDEF(0x0), INT(10), UNDEF(0x0), 'about my day, the princess and the young lady here', UNDEF(0x0), INT(10), UNDEF(0x0), 'contacted me.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#L[3]#l[3]#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38043), UNDEF(0x0), 'Consider it thanks for helping us out with Cao.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#L[3]#l[2[autoL2]]#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38044), UNDEF(0x0), 'After everything that happened back then,', UNDEF(0x0), INT(10), UNDEF(0x0), "I'm glad I reached out to you and built this", UNDEF(0x0), INT(10), UNDEF(0x0), 'lovely working relationship.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.4259033203125), UNDEF(0x0), FLOAT(-9.586997985839844), UNDEF(0x0), FLOAT(-411.31298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3140000104904175), UNDEF(0x0), FLOAT(-6.913000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.4329986572265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[9]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.2529296875), UNDEF(0x0), FLOAT(-9.564998626708984), UNDEF(0x0), FLOAT(-402.6749267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.369999885559082), UNDEF(0x0), FLOAT(15.891998291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8220000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38045), UNDEF(0x0), 'Heard you were pretty out of it back then, Ashen.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Glad everything turned out all right.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[1#400w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38046), UNDEF(0x0), 'Kinda weird that the society has their fingers in so', UNDEF(0x0), INT(10), UNDEF(0x0), "many pies—but anyway, if what you're saying is true,", UNDEF(0x0), INT(10), UNDEF(0x0), "then we'd better be prepared for the worst.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.3409423828125), UNDEF(0x0), FLOAT(-9.284000396728516), UNDEF(0x0), FLOAT(-401.388916015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.481999397277832), UNDEF(0x0), FLOAT(-15.084999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.495999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38047), UNDEF(0x0), 'Agreed. Especially since, as far as I can tell,', UNDEF(0x0), INT(10), UNDEF(0x0), 'your objective here is not to stop us...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38048), UNDEF(0x0), 'Rather, you were hoping to use us as a test of your', UNDEF(0x0), INT(10), UNDEF(0x0), 'convictions.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_4#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38049), UNDEF(0x0), 'Huh...?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.3829345703125), UNDEF(0x0), FLOAT(-9.416000366210938), UNDEF(0x0), FLOAT(-412.0489501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.062999725341797), UNDEF(0x0), FLOAT(-145.906005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3519997596740723), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38050), UNDEF(0x0), 'That is correct. We figured the decision on whether', UNDEF(0x0), INT(10), UNDEF(0x0), 'or not to stop you was best left to those ahead.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(224.88299560546875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.596923828125), UNDEF(0x0), FLOAT(-9.418998718261719), UNDEF(0x0), FLOAT(-414.1300048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.591999053955078), UNDEF(0x0), FLOAT(-163.79498291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.423999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.512939453125), UNDEF(0x0), FLOAT(-9.347000122070312), UNDEF(0x0), FLOAT(-414.1529541015625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.777999877929688), UNDEF(0x0), FLOAT(-165.26898193359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.434999465942383), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.09999084472656), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(20), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38051), UNDEF(0x0), 'However, as someone who lacks a duty of her own—', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38052), UNDEF(0x0), 'The tragedy that lies beyond is too heavy for me', UNDEF(0x0), INT(10), UNDEF(0x0), 'to lament.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.8218994140625), UNDEF(0x0), FLOAT(-9.5), UNDEF(0x0), FLOAT(-411.531005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5199999809265137), UNDEF(0x0), FLOAT(134.63397216796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9389996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-364.8389892578125), UNDEF(0x0), FLOAT(-10.841999053955078), UNDEF(0x0), FLOAT(-411.7760009765625), UNDEF(0x0), FLOAT(228.6519775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(329.23291015625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38053), UNDEF(0x0), 'So... Could you please allow us to see for ourselves?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38054), UNDEF(0x0), 'An unseen, unfathomable design, capable of shaking', UNDEF(0x0), INT(10), UNDEF(0x0), 'the very planet itself, is moving forward as we', UNDEF(0x0), INT(10), UNDEF(0x0), 'speak—', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38055), UNDEF(0x0), 'We want to know if we have the right to be here', UNDEF(0x0), INT(10), UNDEF(0x0), 'when we witness the fated moment occur.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(353.011962890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41593), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41159), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41196), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.10595703125), UNDEF(0x0), FLOAT(-9.523998260498047), UNDEF(0x0), FLOAT(-410.5780029296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3989999294281006), UNDEF(0x0), FLOAT(-168.93896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6380000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.10595703125), UNDEF(0x0), FLOAT(-9.523998260498047), UNDEF(0x0), FLOAT(-410.5780029296875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.943998336791992), UNDEF(0x0), FLOAT(-137.678955078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.744999885559082), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 179,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-363.722900390625), UNDEF(0x0), FLOAT(-10.859996795654297), UNDEF(0x0), FLOAT(-410.6099853515625), UNDEF(0x0), FLOAT(9.448997497558594), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.573974609375), UNDEF(0x0), FLOAT(-10.859996795654297), UNDEF(0x0), FLOAT(-410.35595703125), UNDEF(0x0), FLOAT(4.983999252319336), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-361.928955078125), UNDEF(0x0), FLOAT(-10.788997650146484), UNDEF(0x0), FLOAT(-412.8729248046875), UNDEF(0x0), FLOAT(356.9769287109375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.06591796875), UNDEF(0x0), FLOAT(-9.803997039794922), UNDEF(0x0), FLOAT(-410.7269287109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.965000152587891), UNDEF(0x0), FLOAT(17.68199920654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.1319580078125), UNDEF(0x0), FLOAT(-9.803997039794922), UNDEF(0x0), FLOAT(-410.6729736328125), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-364.9869384765625), UNDEF(0x0), FLOAT(-10.843997955322266), UNDEF(0x0), FLOAT(-412.06494140625), UNDEF(0x0), FLOAT(16.302993774414062), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38056), UNDEF(0x0), 'And given that you all seem to have found your', UNDEF(0x0), INT(10), UNDEF(0x0), 'resolve, I hoped to borrow your assistance in', UNDEF(0x0), INT(10), UNDEF(0x0), 'determining our own.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.22900390625), UNDEF(0x0), FLOAT(-9.39999771118164), UNDEF(0x0), FLOAT(-403.52197265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.864999771118164), UNDEF(0x0), FLOAT(42.0260009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0850000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38057), UNDEF(0x0), "I get what you're sayin' here, but this ain't a place you", UNDEF(0x0), INT(10), UNDEF(0x0), 'can just casually stroll into.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.14892578125), UNDEF(0x0), FLOAT(-9.768997192382812), UNDEF(0x0), FLOAT(-403.1409912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.697999954223633), UNDEF(0x0), FLOAT(-9.59000015258789), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3439998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L[6]#G[1]#M_2#B[4]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38058), UNDEF(0x0), "That's true. The victims' families still haven't been", UNDEF(0x0), INT(10), UNDEF(0x0), 'able to visit and grieve for their loved ones, either.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38059), UNDEF(0x0), "It's something that's been bothering us for a while", UNDEF(0x0), INT(10), UNDEF(0x0), 'now, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[3#100w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38060), UNDEF(0x0), "Yeah. So in that sense, I guess you could say we're in", UNDEF(0x0), INT(10), UNDEF(0x0), 'the same boat here.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.22998046875), UNDEF(0x0), FLOAT(-9.696998596191406), UNDEF(0x0), FLOAT(-402.8399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.187000274658203), UNDEF(0x0), FLOAT(-5.461999893188477), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7019996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.6839599609375), UNDEF(0x0), FLOAT(-10.913997650146484), UNDEF(0x0), FLOAT(-401.22998046875), UNDEF(0x0), FLOAT(191.322998046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '#E_0#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38061), UNDEF(0x0), "Umm... I don't know if I entirely understand, but", UNDEF(0x0), INT(10), UNDEF(0x0), "we're going to fight so that you can face what's ahead.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Is that right?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38062), UNDEF(0x0), "Well, in that case, I'll lend my support!", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_4#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38063), UNDEF(0x0), 'Indeed. Sometimes, something like this is necessary', UNDEF(0x0), INT(10), UNDEF(0x0), 'to move forward. I would appreciate your aid, Lapis.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-367.5489501953125), UNDEF(0x0), FLOAT(-9.420997619628906), UNDEF(0x0), FLOAT(-413.6429443359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.507999420166016), UNDEF(0x0), FLOAT(-130.99798583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.359999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-367.35498046875), UNDEF(0x0), FLOAT(-10.7969970703125), UNDEF(0x0), FLOAT(-414.0909423828125), UNDEF(0x0), FLOAT(308.1448974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-368.0599365234375), UNDEF(0x0), FLOAT(-10.820999145507812), UNDEF(0x0), FLOAT(-415.2689208984375), UNDEF(0x0), FLOAT(308.199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-369.2669677734375), UNDEF(0x0), FLOAT(-10.673999786376953), UNDEF(0x0), FLOAT(-412.6129150390625), UNDEF(0x0), FLOAT(66.83798217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-369.2030029296875), UNDEF(0x0), FLOAT(-10.729999542236328), UNDEF(0x0), FLOAT(-413.4969482421875), UNDEF(0x0), FLOAT(28.180999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-367.6439208984375), UNDEF(0x0), FLOAT(-10.78799819946289), UNDEF(0x0), FLOAT(-413.864013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(28.597999572753906), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-369.0089111328125), UNDEF(0x0), FLOAT(-10.772998809814453), UNDEF(0x0), FLOAT(-414.52294921875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(30.518997192382812), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38064), UNDEF(0x0), 'Please let me bear witness with my own eyes as well—', UNDEF(0x0), INT(10), UNDEF(0x0), 'so that I can preserve Dingo in my memories!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38065), UNDEF(0x0), 'I wanna see things through myself. Then, I can make', UNDEF(0x0), INT(10), UNDEF(0x0), 'a film that not only pays respect to the victims, but', UNDEF(0x0), INT(10), UNDEF(0x0), 'helps others move past the tragedy.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-369.221923828125), UNDEF(0x0), FLOAT(-9.359996795654297), UNDEF(0x0), FLOAT(-412.990966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.039999008178711), UNDEF(0x0), FLOAT(-158.46099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.984999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-363.0439453125), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-401.6229248046875), UNDEF(0x0), FLOAT(183.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-363.8629150390625), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-402.656982421875), UNDEF(0x0), FLOAT(176.23394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-362.35498046875), UNDEF(0x0), FLOAT(-10.92300033569336), UNDEF(0x0), FLOAT(-403.4139404296875), UNDEF(0x0), FLOAT(187.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.4630126953125), UNDEF(0x0), FLOAT(-10.916999816894531), UNDEF(0x0), FLOAT(-401.5458984375), UNDEF(0x0), FLOAT(192.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-360.9840087890625), UNDEF(0x0), FLOAT(-10.911998748779297), UNDEF(0x0), FLOAT(-402.909912109375), UNDEF(0x0), FLOAT(192.38397216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-362.573974609375), UNDEF(0x0), FLOAT(-10.862998962402344), UNDEF(0x0), FLOAT(-410.35595703125), UNDEF(0x0), FLOAT(4.983999252319336), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-363.9439697265625), UNDEF(0x0), FLOAT(-10.861000061035156), UNDEF(0x0), FLOAT(-410.572998046875), UNDEF(0x0), FLOAT(9.448997497558594), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-363.23291015625), UNDEF(0x0), FLOAT(-10.604999542236328), UNDEF(0x0), FLOAT(-410.4749755859375), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-362.2469482421875), UNDEF(0x0), FLOAT(-10.452999114990234), UNDEF(0x0), FLOAT(-403.4259033203125), UNDEF(0x0), FLOAT(185.95196533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12612), UNDEF(0x0), '<#E[3#250w2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38066), UNDEF(0x0), "Perhaps it's a bit presumptuous of me to represent", UNDEF(0x0), INT(10), UNDEF(0x0), 'Liberl in its entirety, but I would also like to stand', UNDEF(0x0), INT(10), UNDEF(0x0), 'alongside the others here.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38067), UNDEF(0x0), "And I know I'm from the Empire, but I'm here today", UNDEF(0x0), INT(10), UNDEF(0x0), 'as a proud member of Thors!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.583984375), UNDEF(0x0), FLOAT(-10.056999206542969), UNDEF(0x0), FLOAT(-422.2449951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.568998336791992), UNDEF(0x0), FLOAT(161.21197509765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.953000068664551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.4879150390625), UNDEF(0x0), FLOAT(-9.991996765136719), UNDEF(0x0), FLOAT(-422.2099609375), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.8339996337890625), UNDEF(0x0), FLOAT(159.218994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9600000381469727), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-364.5499267578125), UNDEF(0x0), FLOAT(-10.887996673583984), UNDEF(0x0), FLOAT(-413.888916015625), UNDEF(0x0), FLOAT(183.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-365.368896484375), UNDEF(0x0), FLOAT(-10.893997192382812), UNDEF(0x0), FLOAT(-414.9229736328125), UNDEF(0x0), FLOAT(176.23394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-363.8609619140625), UNDEF(0x0), FLOAT(-10.906997680664062), UNDEF(0x0), FLOAT(-415.679931640625), UNDEF(0x0), FLOAT(187.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-362.968994140625), UNDEF(0x0), FLOAT(-10.881999969482422), UNDEF(0x0), FLOAT(-413.81201171875), UNDEF(0x0), FLOAT(192.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-362.489990234375), UNDEF(0x0), FLOAT(-10.885997772216797), UNDEF(0x0), FLOAT(-415.1759033203125), UNDEF(0x0), FLOAT(192.38397216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-363.4349365234375), UNDEF(0x0), FLOAT(-10.930999755859375), UNDEF(0x0), FLOAT(-425.138916015625), UNDEF(0x0), FLOAT(356.9769287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-366.492919921875), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-424.3309326171875), UNDEF(0x0), FLOAT(16.302993774414062), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-364.0799560546875), UNDEF(0x0), FLOAT(-10.931999206542969), UNDEF(0x0), FLOAT(-422.6219482421875), UNDEF(0x0), FLOAT(4.983999252319336), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.449951171875), UNDEF(0x0), FLOAT(-10.92599868774414), UNDEF(0x0), FLOAT(-422.8389892578125), UNDEF(0x0), FLOAT(9.448997497558594), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-364.8009033203125), UNDEF(0x0), FLOAT(-10.604999542236328), UNDEF(0x0), FLOAT(-422.3839111328125), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-363.8109130859375), UNDEF(0x0), FLOAT(-10.472000122070312), UNDEF(0x0), FLOAT(-415.6239013671875), UNDEF(0x0), FLOAT(187.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41121), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(500), UNDEF(0x0), INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(502), UNDEF(0x0), INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(503), UNDEF(0x0), INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-371.908935546875), UNDEF(0x0), FLOAT(-5.493000030517578), UNDEF(0x0), FLOAT(-430.6739501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.005000114440918), UNDEF(0x0), FLOAT(101.48898315429688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5289993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-371.9339599609375), UNDEF(0x0), FLOAT(-5.493000030517578), UNDEF(0x0), FLOAT(-430.794921875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.005000114440918), UNDEF(0x0), FLOAT(101.48898315429688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5289993286132812), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.099998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-358.3359375), UNDEF(0x0), FLOAT(-6.990999221801758), UNDEF(0x0), FLOAT(-432.14697265625), UNDEF(0x0), FLOAT(354.097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-373.011962890625), UNDEF(0x0), FLOAT(-6.708000183105469), UNDEF(0x0), FLOAT(-430.760986328125), UNDEF(0x0), FLOAT(15.92599868774414), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41121), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(500), UNDEF(0x0), INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(502), UNDEF(0x0), INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(503), UNDEF(0x0), INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.31494140625), UNDEF(0x0), FLOAT(-9.577999114990234), UNDEF(0x0), FLOAT(-422.5819091796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.467998504638672), UNDEF(0x0), FLOAT(-128.64495849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2079997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38068), UNDEF(0x0), 'Nadia, Swin, Lapis. I apologize, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38069), UNDEF(0x0), '...I will not be holding back!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38070), UNDEF(0x0), 'After all, we ARE going up against a dual-wielding', UNDEF(0x0), INT(10), UNDEF(0x0), "Dominion and the Blood and Iron Chancellor's", UNDEF(0x0), INT(10), UNDEF(0x0), 'former governor general.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38071), UNDEF(0x0), 'I will face you as though I were fighting the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Oathbreaker. Or perhaps even McBurn!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.847900390625), UNDEF(0x0), FLOAT(-9.329998016357422), UNDEF(0x0), FLOAT(-415.740966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.995998382568359), UNDEF(0x0), FLOAT(-4.878999710083008), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4519996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38072), UNDEF(0x0), "<S5>Hey, don't you think you guys should take it", UNDEF(0x0), INT(10), UNDEF(0x0), 'down a notch?!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.971923828125), UNDEF(0x0), FLOAT(-9.27199935913086), UNDEF(0x0), FLOAT(-413.875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.090999603271484), UNDEF(0x0), FLOAT(34.57099914550781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.311999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38073), UNDEF(0x0), "Personally, I'm honored by their enthusiasm!", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.2869873046875), UNDEF(0x0), FLOAT(-9.534000396728516), UNDEF(0x0), FLOAT(-415.177978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.180999755859375), UNDEF(0x0), FLOAT(20.66699981689453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.234999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38074), UNDEF(0x0), "I wouldn't have it any other way!", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38075), UNDEF(0x0), "RX, Golden Butterfly—let's do this!", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.6749267578125), UNDEF(0x0), FLOAT(-9.829998016357422), UNDEF(0x0), FLOAT(-418.3509521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.12999999523162842), UNDEF(0x0), FLOAT(-175.3919677734375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.091999053955078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.6749267578125), UNDEF(0x0), FLOAT(-9.829998016357422), UNDEF(0x0), FLOAT(-418.3509521484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.929999351501465), UNDEF(0x0), FLOAT(177.824951171875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.091999053955078), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-364.4879150390625), UNDEF(0x0), FLOAT(-10.887996673583984), UNDEF(0x0), FLOAT(-413.8929443359375), UNDEF(0x0), FLOAT(183.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-365.4749755859375), UNDEF(0x0), FLOAT(-10.893997192382812), UNDEF(0x0), FLOAT(-414.929931640625), UNDEF(0x0), FLOAT(176.23394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-363.6669921875), UNDEF(0x0), FLOAT(-10.906997680664062), UNDEF(0x0), FLOAT(-415.7039794921875), UNDEF(0x0), FLOAT(187.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-362.968994140625), UNDEF(0x0), FLOAT(-10.881999969482422), UNDEF(0x0), FLOAT(-413.81201171875), UNDEF(0x0), FLOAT(192.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38076), UNDEF(0x0), 'In that case, everyone...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38077), UNDEF(0x0), 'Let the battle begin!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_18_00

    CallFunction("EVENT_BEGIN", [INT(843)])
    CallFunction("camera_lookat", [FLOAT(-363.0989990234375), FLOAT(-9.599998474121094), FLOAT(-409.43994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.909000396728516), FLOAT(-173.6669921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.675999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3b19'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_3b20'])
    CallFunction("PTRT_LOAD", [INT(2), 'svis3_3b20_01'])
    CallFunction("PTRT_LOAD", [INT(3), 'svis3_3b21'])
    CallFunction("PTRT_LOAD", [INT(4), 'svis3_3b21_01'])
    CallFunction("PTRT_LOAD", [INT(5), 'svis3_3b22'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3chapter03b__51a', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3chapter03b__51b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3chapter03b__52a', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'event/ev3chapter03b__52b', INT(1)])
    CallFunction("chr_create", [INT(14), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(131), '', '', INT(0)])
    CallFunction("chr_create", [INT(138), '', '', INT(0)])
    CallFunction("chr_create", [INT(164), '', '', INT(0)])
    CallFunction("chr_create", [INT(183), '', '', INT(0)])
    CallFunction("chr_create", [INT(12612), '', '', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [INT(40000), 'chr9990', '', or1(INT(8), INT(4))])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr9990', '', or1(INT(8), INT(4))])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(138), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(164), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(183), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12612), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(14), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(131), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(164), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(138), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(183), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(12612), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(14), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvRyoteMaeLoop', INT(0)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvTemuneLoop', INT(0)])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvRyoteSiriLoop', INT(0)])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvSianFLoop', INT(0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvUdegumiFLoop', INT(0)])
    Command("SetAnimation", [INT(62), INT(3), 'AniAttachWeaponDisarm', INT(0)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(17), INT(16)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("CHR_ERASE", [INT(40000)])
    CallFunction("CHR_ERASE", [LoadVar("VAR_0")])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-362.0509033203125), FLOAT(-10.92300033569336), FLOAT(-401.302978515625), FLOAT(186.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-362.6329345703125), FLOAT(-10.9219970703125), FLOAT(-401.9749755859375), FLOAT(184.79998779296875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-363.2550048828125), FLOAT(-10.9219970703125), FLOAT(-402.760009765625), FLOAT(182.2659912109375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.7340087890625), FLOAT(-10.917999267578125), FLOAT(-401.43798828125), FLOAT(185.71099853515625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-361.3280029296875), FLOAT(-10.913997650146484), FLOAT(-402.8739013671875), FLOAT(190.59295654296875)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-363.9779052734375), FLOAT(-10.840999603271484), FLOAT(-412.198974609375), FLOAT(107.1829833984375)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-363.1319580078125), FLOAT(-10.866996765136719), FLOAT(-413.208984375), FLOAT(326.492919921875)])
    CallFunction("chr_look_chr", [INT(164), INT(131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(131), INT(164), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-362.708984375), FLOAT(-10.89999771118164), FLOAT(-417.4219970703125), FLOAT(30.73999786376953)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-361.375), FLOAT(-10.87399673461914), FLOAT(-416.9259033203125), FLOAT(306.992919921875)])
    CallFunction("chr_look_chr", [INT(138), INT(121), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(121), INT(138), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-366.7109375), FLOAT(-10.847000122070312), FLOAT(-414.3909912109375), FLOAT(50.33000183105469)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-366.02294921875), FLOAT(-10.888999938964844), FLOAT(-414.9208984375), FLOAT(354.718994140625)])
    CallFunction("chr_look_chr", [INT(12612), INT(183), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(183), INT(12612), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-364.7919921875), FLOAT(-10.852996826171875), FLOAT(-412.4559326171875), FLOAT(101.74600219726562)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-362.4029541015625), FLOAT(-10.856998443603516), FLOAT(-412.7569580078125), FLOAT(283.929931640625)])
    CallFunction("chr_look_chr", [INT(14), INT(131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(62), INT(164), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-363.5159912109375), FLOAT(-10.604999542236328), FLOAT(-412.6219482421875), FLOAT(7.5)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-362.2469482421875), FLOAT(-10.452999114990234), FLOAT(-403.4259033203125), FLOAT(185.95196533203125)])
    CallFunction("chr_look_chr", [INT(23), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(17), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(40000), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-362.27294921875), FLOAT(-10.92300033569336), FLOAT(-403.4229736328125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_131"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(23), LoadResult(0)])

    Label("Loc_131")

    CallFunction("camera_lookat", [FLOAT(-362.3369140625), FLOAT(-10.647998809814453), FLOAT(-404.5079345703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.281000137329102), FLOAT(164.80499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.048999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(41.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-362.56591796875), FLOAT(-10.602996826171875), FLOAT(-404.555908203125), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.540998458862305), FLOAT(171.36798095703125), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.052999496459961), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(41.09999084472656), INT(4), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(41210)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(14), INT(23), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [INT(62), INT(23), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(2.5)])
    Command("Cmd_system_03", [INT(14), INT(0), 'EV_03B_18_00_TURN_LUCREZIA'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_system_03", [INT(62), INT(0), 'EV_03B_18_00_TURN_RIXIA'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-363.864990234375), FLOAT(-9.73699951171875), FLOAT(-412.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.535999298095703), FLOAT(165.50897216796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.439999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(70), INT(1)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_SHOW", [INT(173)])
    Command("Cmd_system_03", [INT(65535), INT(241), 'EV_03B_18_00_LOOK_KEVIN'])
    Command("Cmd_system_03", [INT(164), INT(0), 'EV_03B_18_00_TURN_ZITA'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(131), INT(0), 'EV_03B_18_00_TURN_ASHEN'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_wait_turn", [INT(14)])
    CallFunction("chr_wait_turn", [INT(62)])
    CallFunction("chr_wait_turn", [INT(164)])
    Command("Cmd_text_06", [INT(17), '<#E_4#M_2#B_0>', INT(11), INT(37983), 'Princesa Zita e Ashen...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', INT(11), INT(37984), 'Bem ao lado da Borboleta Dourada, também...', INT(10), 'E o RX?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.4189453125), FLOAT(-9.46999740600586), FLOAT(-412.6510009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.7199997901916504), FLOAT(-155.448974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.250999927520752), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(5), INT(1)])
    CallFunction("chr_look_chr", [INT(62), INT(17), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_display_name", [INT(62), 'Yin'])
    Command("Cmd_text_06", [INT(62), '<#E[1]#M_2#B_0>', INT(11), INT(37985), 'Nadia, Swin. Vejo que finalmente conseguiram.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.843994140625), FLOAT(-9.46999740600586), FLOAT(-412.0079345703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.046999931335449), FLOAT(161.5489501953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4169998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvTekosiTeburi', INT(-1)])
    Command("Cmd_text_06", [INT(131), '<#E[1]#M_2#B_0>', INT(11), INT(37986), 'Como esperado da renomada Iscariot. Embora eu', INT(10), 'imagine que sua Estigma e o olho da santa tiveram', INT(10), 'um papel nisso também.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(131), '#E_0#M_2#B_0'])
    Command("Cmd_text_06", [INT(164), '<#E_4#M_0#B_0>', INT(11), INT(37987), 'Assim como Sir Rufus e Lady Lapis, imagino.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.2760009765625), FLOAT(-9.314998626708984), FLOAT(-403.5599365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.000999450683594), FLOAT(29.42699432373047), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.315000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(23), '#E[9]#M_A#B_0'])
    CallFunction("chr_look_dir", [INT(23), INT(-15), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_A#B_0>', INT(11), INT(37988), 'Ora, ora. Eu tive um pressentimento lá em Tharbad...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_A#B_0>', INT(11), INT(37989), '...mas quando a gente joga Basel na mistura, acontece que vocês', INT(10), 'têm muito mais gente ajudando do que eu tinha', INT(10), 'pensado inicialmente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(12612), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-363.8189697265625), FLOAT(-9.534000396728516), FLOAT(-412.1820068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.015999995172023773), FLOAT(169.97796630859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4559998512268066), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-363.7469482421875), FLOAT(-9.534000396728516), FLOAT(-412.1829833984375), INT(10), INT(3), INT(-1)])
    CallFunction("terminate", [INT(14), INT(0)])
    CallFunction("terminate", [INT(62), INT(0)])
    CallFunction("terminate", [INT(65535), INT(241)])
    CallFunction("terminate", [INT(164), INT(0)])
    CallFunction("terminate", [INT(131), INT(0)])
    CallFunction("chr_turn_to", [INT(183), FLOAT(25.763999938964844), FLOAT(0.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', INT(11), INT(37990), 'Vejamos, temos Elsaim, Heiyue...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-366.2279052734375), FLOAT(-9.534000396728516), FLOAT(-414.823974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0989999771118164), FLOAT(21.00799560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.189999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(150), INT(1)])
    CallFunction("camera_lookat", [FLOAT(-366.1968994140625), FLOAT(-9.534000396728516), FLOAT(-414.8359375), INT(10), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(183)])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvSianFEnd', INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTeburi', INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(37991), '...e, caramba, até a Lila de Liberl?', INT(10), 'Poxa, quanto tempo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-366.5509033203125), FLOAT(-9.574996948242188), FLOAT(-414.2659912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.500999450683594), FLOAT(156.18597412109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6710000038146973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(1)])
    CallFunction("CHR_SHOW", [INT(183)])
    CallFunction("chr_face", [INT(12612), '#E[1]#M_0#B_0'])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvRyoteMae', INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_display_name", [INT(12612), 'Lila'])
    Command("Cmd_text_06", [INT(12612), '<#E[9#300w8[autoE8]]#M_0#B_0>', INT(11), INT(37992), 'De fato. Para esclarecer, estou agindo como representante da', INT(10), 'União Técnica de Zemuria Ocidental.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(183), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(37993), 'E a Mint está aqui como membro da união técnica', INT(10), 'também, então? Em vez de representante da Thors,', INT(10), 'eu suponho.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_A#B_0>', INT(11), INT(37994), 'Da última vez que nos vimos, solicitei seus serviços para', INT(10), 'o meu Helmord durante o incidente da Torre Retributiva.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(183), INT(24), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvRyoteSiriEnd', INT(-1)])
    Command("Cmd_text_06", [INT(183), '<#E[5]#M_0#B_0>', INT(11), INT(37995), 'Na época em que dei os toques finais nele no', INT(10), 'porão do Arseille II, né?'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-366.6649169921875), FLOAT(-9.541000366210938), FLOAT(-414.2979736328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.5), FLOAT(-130.4429931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(17), INT(183), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(183), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(183), INT(0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvHookaki', INT(-1)])
    Command("Cmd_text_06", [INT(183), '<#E_8#M_0#B_0>', INT(11), INT(37996), 'Estava bem confiante em como aumentei a potência,', INT(10), 'mas, ah, sei que meio que estraguei as configurações.', INT(10), 'Você não se machucou muito, machucou?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(37997), 'Eu me saí bem o suficiente. O visor de saída simplesmente', INT(10), 'estava invertido — nada que eu não pudesse arrumar', INT(10), 'manualmente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_8#M_0#B_0>', INT(11), INT(37998), 'Felizmente, o Professor Schmidt e o Instrutor', INT(10), 'Makarov conseguiram me avisar do problema com', INT(10), 'antecedência.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(183), '<#E[5]#M_0#B_0>', INT(11), INT(37999), 'Bom, fico feliz em saber. ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(183), INT(17), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(183), '<#E[E]#M_0#B_0>', INT(11), INT(38000), 'Ah! E vocês três devem ser o Swin, a Nananá e', INT(10), 'a Lapi!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvYaa', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(183), '<#E[5]#M_4#B_0>', INT(11), INT(38001), 'Nunca tivemos a chance de nos conhecer dois anos atrás, né?', INT(10), 'Bom, prazer em finalmente conhecer vocês! ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.0069580078125), FLOAT(-9.612998962402344), FLOAT(-402.7899169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.983999252319336), FLOAT(-9.423999786376953), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4719996452331543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvYaaEnd', INT(-1), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E[9]#M_0#B_0'])
    CallFunction("EMO_HIYAASE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(18), '#E_8#M_0#B_0'])
    CallFunction("EMO_HIYAASE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_A#B_0>', INT(11), INT(38002), 'É-É, igualmente... Ouvimos falar muito de você,', INT(10), 'na verdade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#L[6]#G[4]#M_0#B_0>', INT(11), INT(38003), "...'Nananá', hein? Acho que tá bom, mas pessoalmente,", INT(10), 'eu faria melhor.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-361.35595703125), FLOAT(-9.680000305175781), FLOAT(-402.93798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.3489990234375), FLOAT(-2.060999870300293), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1079998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.0)])
    CallFunction("chr_face", [INT(173), '#E_6#M_2#B_0'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvUdegumiF', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E[7]#M_2#B_0>', INT(11), INT(38004), 'Hmph. Prazer em te conhecer e tal, mas não', INT(10), 'gosto de receber um apelido tão sem graça.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(183), '<#E_4#M_4#B_0>', INT(11), INT(38005), 'Ah, acho que tenho um pirulito comigo.', INT(10), 'Quer um, Lapi?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(173), '#E_4#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.6499998569488525)])
    CallFunction("chr_face", [INT(173), '#E[5]#M_4#B_0'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvInori', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E[5]#M_4#B_0>', INT(11), INT(38006), '<S5>É claro que eu quero!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.3499755859375), FLOAT(-9.333000183105469), FLOAT(-403.64599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.201000213623047), FLOAT(34.65899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-361.64697265625), FLOAT(-10.900997161865234), FLOAT(-416.8590087890625), FLOAT(30.73999786376953)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-360.77099609375), FLOAT(-10.875999450683594), FLOAT(-416.44091796875), FLOAT(306.992919921875)])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E[9]#M_0#B[7]'])
    CallFunction("EMO_HIYAASE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_8#M_0#B_0'])
    CallFunction("EMO_HIYAASE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(18), '#E_8#M_0#B_0'])
    CallFunction("EMO_HIYAASE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(24), '#E[9]#M_0#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(173), '#E_4#M_4#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(183), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(38007), 'Ouvi tudo sobre o que aconteceu em Basel, a propósito.', INT(10), 'Você é uma garota muito talentosa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(183), '<#E_0#M_0#B_0>', INT(11), INT(38008), 'Por favor, não foi nada! Ah, e prazer em te conhecer', INT(10), 'também, Sr. Presunto Acebolado.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumi', INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#L[7]#G[4]#M_6#B_0>', INT(11), INT(38009), '<S5>É Kevin Graham! Kevin! Graham!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[9]#M_2#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumiEnd', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-361.1658935546875), FLOAT(-9.606998443603516), FLOAT(-417.2509765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.09299999475479126), FLOAT(-2.6459999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5749998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("camera_lookat", [FLOAT(-361.251953125), FLOAT(-9.606998443603516), FLOAT(-417.27099609375), INT(10), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(173), INT(121), FLOAT(1.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvInoriEnd', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(17), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(121), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(18), INT(121), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(24), INT(121), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(23), '#L_0#G[5]#M_0'])
    CallFunction("chr_look_chr", [INT(23), INT(121), FLOAT(0.5999999046325684)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(23), '<#L_0#G[5]#M_0#B_0>', INT(11), INT(38010), 'Enfim, vejo que temos a Marielle conosco também.', INT(10), 'E o sempre infame Salvatore Gotti.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#L[1]#G[1]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(23), INT(-10), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-362.2779541015625), FLOAT(-9.292999267578125), FLOAT(-403.52392578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.397998809814453), FLOAT(-32.68699645996094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1419997215270996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("chr_turn_to", [INT(138), FLOAT(327.4609375), INT(0), INT(0), INT(3)])
    CallFunction("chr_face", [INT(23), '#L[1]#G[1]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(23), '<#L[6]#G[1]#M_2#B_0>', INT(11), INT(38011), 'Achei que vocês dois eram gente boa. Mas aí encontro', INT(10), 'vocês num lugar como este?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(121), '<#E_8#M_0#B_0>', INT(11), INT(38012), 'B-Bem...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(138), '<#E[1]#M_0#B_0>', INT(11), INT(38013), 'Essa doeu... Olha, sou apenas uma das pessoas', INT(10), 'envolvidas na Fundação de Restauração de Creil.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-361.126953125), FLOAT(-9.418998718261719), FLOAT(-416.658935546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.901998519897461), FLOAT(-149.51495361328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.11199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(138), '<#E[3]#M_2#B_0>', INT(11), INT(38014), 'Vim pra cá assim que consegui permissão para fazer uma', INT(10), 'pesquisa de campo nas ruínas da vila.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(138), '<#E_2#M_2#B_0>', INT(11), INT(38015), 'Só estou tentando me aproximar dos sentimentos de pesar e', INT(10), 'luto que permanecem neste lugar...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(121), '#E[1]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(121), INT(-10), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(121), '<#E[1]#M_2#B_0>', INT(11), INT(38016), 'Eu sei que este não é o tipo de lugar para se levar na brincadeira...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(121), INT(0), INT(0), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvTemuneEnd', INT(-1)])
    Command("Cmd_text_06", [INT(121), '<#E_2#M_2#B_0>', INT(11), INT(38017), '...mas porque eu sei que algo grande vai', INT(10), 'acontecer aqui, e em breve—'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_look_reset", [INT(121), FLOAT(0.0)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvRyoteMiru', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(121), '#L[1]#G[5]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-361.56494140625), FLOAT(-9.528999328613281), FLOAT(-416.6129150390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.591999053955078), FLOAT(-172.2030029296875), FLOAT(-6.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.931999921798706), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.4869384765625), FLOAT(-10.914997100830078), FLOAT(-401.2939453125), FLOAT(185.71099853515625)])
    CallFunction("chr_look_dir", [INT(121), INT(-10), INT(0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(121), '<#L[1#300w0[autoL0]]#G[5#300w1]#M_2#B_0>', INT(11), INT(38018), 'Eu só queria ver este lugar com meus próprios olhos.', INT(10), 'O lugar onde o Dingo morreu. E queria', INT(10), 'sentir o que ele sentiu em seus momentos finais...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_A#B_0>', INT(11), INT(38019), 'Marielle...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_0#M_A#B_0>', INT(11), INT(38020), 'Então você veio aqui como a... não, como uma repórter,', INT(10), 'hein?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', INT(11), INT(38021), 'Você é mesmo osso duro de roer, Marielle.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.2869873046875), FLOAT(-9.405998229980469), FLOAT(-403.636962890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.15799999237060547), FLOAT(20.018997192382812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3189997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvRyoteMiruEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(121), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(121), INT(23), FLOAT(0.0)])
    CallFunction("chr_face", [INT(23), '#E[9]#M[H]#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(38022), 'Bem, quando você coloca assim, não tem muito', INT(10), 'mais que eu possa dizer, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.60693359375), FLOAT(-9.58599853515625), FLOAT(-413.4549560546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.4629998207092285), FLOAT(7.403999328613281), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7189998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("camera_lookat", [FLOAT(-363.5599365234375), FLOAT(-9.584999084472656), FLOAT(-413.4619140625), INT(8), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-361.8409423828125), FLOAT(-10.884998321533203), FLOAT(-416.7459716796875), FLOAT(30.73999786376953)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("PARTY_LOOK_CHR", [INT(164), FLOAT(0.5999999046325684), FLOAT(0.09999999403953552)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(38023), 'Mas aposto que vocês usaram isso de desculpa pra vir', INT(10), 'junto e montar esse bloqueio pra gente aqui.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvRyoteMaeEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(164), '<#E_2#M_2#B_0>', INT(11), INT(38024), 'Está correto.'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-363.72900390625), FLOAT(-9.437999725341797), FLOAT(-412.10595703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.0019999993965029716), FLOAT(159.720947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6729998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-363.8619384765625), FLOAT(-9.437999725341797), FLOAT(-412.1539306640625), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.0019999993965029716), FLOAT(159.720947265625), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6729998588562012), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(20), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(40), INT(1)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.1439208984375), FLOAT(-10.855998992919922), FLOAT(-412.409912109375), FLOAT(7.399999618530273)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-362.033935546875), FLOAT(-10.859996795654297), FLOAT(-412.9539794921875), FLOAT(7.399999618530273)])
    CallFunction("chr_face", [INT(131), '#E[1]#M[2]#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(131), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(131), '<#E[1]#M_2#B_0>', INT(11), INT(38025), 'Visto que o exército da República isolou esta área,', INT(10), 'precisávamos de um pretexto pra vir até aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(131), '<#E_2#M_2#B_0>', INT(11), INT(38026), 'Mas quanto ao Heiyue... Várias das vítimas aqui', INT(10), 'eram do Oriente. E como tal, temos o direito', INT(10), 'de oferecer nossas condolências.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(164), '#E[1]#M_2#B_0'])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvTemune', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(164), '<#E[1]#M_2#B_0>', INT(11), INT(38027), 'Da minha parte, tenho trabalhado tanto com o', INT(10), 'Diretor Gotti quanto com a Marielle pra ajudar a obter', INT(10), 'o que quer que precisem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(164), '<#E_2#M_2#B_0>', INT(11), INT(38028), 'E isso além de garantir que a mulher a quem nosso', INT(10), 'país deve seu bem-estar contínuo permaneça sã', INT(10), 'e salva.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-364.888916015625), FLOAT(-9.479999542236328), FLOAT(-412.2459716796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.4079999923706055), FLOAT(104.54598999023438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5679998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-362.9439697265625), FLOAT(-10.9219970703125), FLOAT(-401.8619384765625), FLOAT(181.6939697265625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-363.742919921875), FLOAT(-10.9219970703125), FLOAT(-402.740966796875), FLOAT(175.2030029296875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-362.2469482421875), FLOAT(-10.92300033569336), FLOAT(-403.427001953125), FLOAT(185.95196533203125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.4869384765625), FLOAT(-10.916000366210938), FLOAT(-401.2939453125), FLOAT(191.322998046875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-360.919921875), FLOAT(-10.913997650146484), FLOAT(-402.949951171875), FLOAT(197.86700439453125)])
    CallFunction("chr_look_chr", [INT(164), INT(14), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_look_chr", [INT(131), INT(62), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.25)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvUdegumiFEnd', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(164), '<#E_0#M_0#B_0>', INT(11), INT(38029), 'Felizmente, pra nos ajudar nessas empreitadas,', INT(10), 'conseguimos a ajuda de mais alguns pelo', INT(10), 'caminho — incluindo essas duas mulheres.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_forward", [INT(62), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_forward", [INT(14), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-363.19189453125), FLOAT(-9.77199935913086), FLOAT(-410.326904296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.4489998817443848), FLOAT(9.288997650146484), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8619999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-363.25390625), FLOAT(-9.715999603271484), FLOAT(-410.3179931640625), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.28600001335144043), FLOAT(7.375999450683594), FLOAT(2.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.860999584197998), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("CHR_ERASE", [INT(164)])
    CallFunction("CHR_ERASE", [INT(131)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-362.7769775390625), FLOAT(-10.920997619628906), FLOAT(-401.866943359375), FLOAT(181.6939697265625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-363.409912109375), FLOAT(-10.920997619628906), FLOAT(-402.7130126953125), FLOAT(175.2030029296875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-362.2469482421875), FLOAT(-10.92300033569336), FLOAT(-403.427001953125), FLOAT(185.95196533203125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.3349609375), FLOAT(-10.916000366210938), FLOAT(-401.2999267578125), FLOAT(191.322998046875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-361.0809326171875), FLOAT(-10.90999984741211), FLOAT(-402.89794921875), FLOAT(197.86700439453125)])
    CallFunction("chr_stop_move", [INT(14), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(62), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-364.6708984375), FLOAT(-10.852996826171875), FLOAT(-411.3218994140625), FLOAT(34.50999450683594)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-362.2049560546875), FLOAT(-10.837997436523438), FLOAT(-411.4769287109375), FLOAT(350.1749267578125)])
    CallFunction("chr_look_chr", [INT(17), INT(62), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(62), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(164), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(131), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(62), INT(18), FLOAT(0.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_move_to", [INT(14), FLOAT(-363.783935546875), FLOAT(-10.859996795654297), FLOAT(-410.659912109375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(-362.64599609375), FLOAT(-10.86199951171875), FLOAT(-410.346923828125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_end_turn", [INT(14), FLOAT(7.0), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(3), INT(1)])
    CallFunction("chr_set_move_end_turn", [INT(62), FLOAT(7.0), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(3), INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-363.263916015625), FLOAT(-9.54800033569336), FLOAT(-402.7579345703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.8979997634887695), FLOAT(14.181999206542969), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0979995727539062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(1)])
    CallFunction("CHR_SHOW", [INT(131)])
    CallFunction("CHR_SHOW", [INT(164)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-362.388916015625), FLOAT(-10.868000030517578), FLOAT(-412.991943359375), FLOAT(339.9649658203125)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-364.4169921875), FLOAT(-10.840999603271484), FLOAT(-412.1419677734375), FLOAT(17.25)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-363.6669921875), FLOAT(-10.862998962402344), FLOAT(-410.6739501953125), FLOAT(7.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-362.7178955078125), FLOAT(-10.86199951171875), FLOAT(-410.3380126953125), FLOAT(7.0)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0>', INT(11), INT(38030), 'Não posso dizer que tô surpreso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E[3]#M_2#B_0>', INT(11), INT(38031), 'O local de uma tragédia indescritível, com outra', INT(10), 'possivelmente logo ali na esquina... Só faz sentido', INT(10), 'que elas estejam aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_0#B_0>', INT(11), INT(38032), 'Nadia, Swin...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.3369140625), FLOAT(-9.404998779296875), FLOAT(-404.5789794921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4979991912841797), FLOAT(176.55999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.057999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("chr_look_chr", [INT(23), INT(62), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(62), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_2#B_0>', INT(11), INT(38033), 'É simplesmente o trabalho pro qual fui contratado.', INT(10), 'Minhas desculpas, Kevin.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(62), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_2#B_0>', INT(11), INT(38034), 'Pessoalmente, não quero cruzar lâminas com você, mas', INT(10), 'tô numa posição em que não posso fazer diferente.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.3709716796875), FLOAT(-9.319999694824219), FLOAT(-403.6658935546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.4449996948242188), FLOAT(37.71699523925781), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4809999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', INT(11), INT(38035), 'Não precisa se desculpar. Só fico feliz que achou um jeito', INT(10), 'de andar sob a luz do sol.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(14), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(23), '<#E_A#M_2#B_0>', INT(11), INT(38036), 'Mas sobre o porquê da Nº III da Sociedade estar aqui...', INT(10), 'Honestamente, nem quero perguntar.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.802978515625), FLOAT(-9.504997253417969), FLOAT(-409.8939208984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.8999998569488525), FLOAT(11.779998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9069995880126953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("CHR_ERASE", [INT(164)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-362.5499267578125), FLOAT(-10.862998962402344), FLOAT(-412.9749755859375), FLOAT(339.9649658203125)])
    CallFunction("chr_face", [INT(18), '#E_A#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(18), INT(14), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiF', INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(17), INT(14), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(18), '<#E_A#M_2#B_0>', INT(11), INT(38037), 'E você tá aí parada como se a gente tivesse se', INT(10), 'encontrando pra um chá da tarde.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvSian', INT(-1)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(38038), 'Você tá agindo por conta própria agora, igual ao', INT(10), 'Lobo Sinistro, né? É raro te ver não', INT(10), 'trabalhando ao lado do Quebrador de Juramentos.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(14), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(14), '<#E[1]#M_0#B_0>', INT(11), INT(38039), 'Estou simplesmente aqui de olho no plano do', INT(10), 'presidente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(14), '<#E_0#M_0#B_0>', INT(11), INT(38040), 'Suponho que meu objetivo principal é descobrir o alvo', INT(10), 'do patrocinador dos mascarados — o que pretendo', INT(10), 'fazer.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.5269775390625), FLOAT(-9.379997253417969), FLOAT(-410.7119140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.12999999523162842), FLOAT(165.5489501953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8869996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(50), INT(1)])
    CallFunction("CHR_SHOW", [INT(164)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvSianF', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(14), '<#E[1]#M_0#B_0>', INT(11), INT(38041), 'Embora pareça que tanto Campanella quanto Walter', INT(10), 'conseguiram assentos na primeira fila pra esse show em', INT(10), 'particular.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(14), INT(0), INT(10), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(14), '<#E_0#M_0#B[3]>', INT(11), INT(38042), 'No entanto, bem quando eu estava pensando no que faria', INT(10), 'do meu dia, a princesa e a jovem aqui', INT(10), 'me contataram.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(131), INT(14), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(131), '<#L[3]#l[3]#G[2]#M_0#B_0>', INT(11), INT(38043), 'Considere como um agradecimento por nos ajudar com o Cao.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(131), '<#L[3]#l[2[autoL2]]#G[2]#M_0#B_0>', INT(11), INT(38044), 'Depois de tudo que aconteceu naquela época,', INT(10), 'fico feliz por ter te procurado e construído esta', INT(10), 'adorável relação de trabalho.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("PTRT_SHOW", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-362.4259033203125), FLOAT(-9.586997985839844), FLOAT(-411.31298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.3140000104904175), FLOAT(-6.913000106811523), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.4329986572265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("PARTY_LOOK_CHR", [INT(131), FLOAT(0.0), FLOAT(0.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(4), FLOAT(1.0)])
    CallFunction("PTRT_ERASE", [INT(3), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EMO_HIYAASE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(18), '#E[9]#M_A#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_A#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvSianEnd', INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(-363.2529296875), FLOAT(-9.564998626708984), FLOAT(-402.6749267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.369999885559082), FLOAT(15.891998291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8220000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(1)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0>', INT(11), INT(38045), 'Ouvi dizer que você estava bem mal naquela época, Cinzento.', INT(10), 'Fico feliz que tudo tenha acabado bem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E[1#400w2[autoE2]]#M_2#B_0>', INT(11), INT(38046), 'Meio estranho a Sociedade estar metida em tantas', INT(10), 'coisas — mas enfim, se o que diz é verdade,', INT(10), 'então é melhor estarmos preparados pro pior.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-361.3409423828125), FLOAT(-9.284000396728516), FLOAT(-401.388916015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.481999397277832), FLOAT(-15.084999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.495999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(121)])
    CallFunction("CHR_ERASE", [INT(131)])
    CallFunction("CHR_ERASE", [INT(138)])
    CallFunction("CHR_ERASE", [INT(183)])
    CallFunction("CHR_ERASE", [INT(12612)])
    CallFunction("CHR_HEAD_YES", [INT(24), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', INT(11), INT(38047), 'De acordo. Especialmente porque, pelo que vejo,', INT(10), 'seu objetivo aqui não é nos impedir...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', INT(11), INT(38048), 'Pelo contrário, você esperava nos usar como teste de suas', INT(10), 'convicções.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_4#M_2#B_0>', INT(11), INT(38049), 'Hã...?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-364.3829345703125), FLOAT(-9.416000366210938), FLOAT(-412.0489501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.062999725341797), FLOAT(-145.906005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3519997596740723), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(164), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(164), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(164), '<#E[3]#M_2#B_0>', INT(11), INT(38050), 'Isso é verdade. Achamos que a decisão de parar', INT(10), 'vocês ou não ficaria melhor com quem está adiante.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(164), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(164), '#E_2#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(164), FLOAT(224.88299560546875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-364.596923828125), FLOAT(-9.418998718261719), FLOAT(-414.1300048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.591999053955078), FLOAT(-163.79498291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.423999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-364.512939453125), FLOAT(-9.347000122070312), FLOAT(-414.1529541015625), INT(15), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.777999877929688), FLOAT(-165.26898193359375), FLOAT(-0.0), INT(15), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.434999465942383), INT(15), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.09999084472656), INT(15), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(500), INT(1)])
    CallFunction("chr_look_dir", [INT(164), INT(20), INT(-40), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(164), '<#E_0#M_0#B_0>', INT(11), INT(38051), 'Porém, como alguém que não tem um dever próprio—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(164), '<#E_2#M_2#B_0>', INT(11), INT(38052), 'A tragédia que está adiante é pesada demais para eu', INT(10), 'lamentar.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_reset", [INT(164), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(131), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-364.8218994140625), FLOAT(-9.5), FLOAT(-411.531005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.5199999809265137), FLOAT(134.63397216796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9389996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("PARTY_LOOK_CHR", [INT(164), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(121)])
    CallFunction("CHR_SHOW", [INT(131)])
    CallFunction("CHR_SHOW", [INT(138)])
    CallFunction("CHR_SHOW", [INT(183)])
    CallFunction("CHR_SHOW", [INT(12612)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-364.8389892578125), FLOAT(-10.841999053955078), FLOAT(-411.7760009765625), FLOAT(228.6519775390625)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_turn_to", [INT(164), FLOAT(329.23291015625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(164), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(164), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(131), '#E_2#M_2#B_0'])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(5), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(164), '<#E_2#M_2#B_0>', INT(11), INT(38053), 'Então... Poderiam por favor nos deixar ver com nossos próprios olhos?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(164), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvTemune', INT(-1)])
    Command("Cmd_text_06", [INT(164), '<#E[7]#M_2#B_0>', INT(11), INT(38054), 'Um plano oculto e insondável, capaz de abalar', INT(10), 'o próprio planeta, está avançando enquanto', INT(10), 'falamos—'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("chr_look_dir", [INT(164), INT(0), INT(0), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(164), '<#E_6#M_2#B_0>', INT(11), INT(38055), 'Queremos saber se temos o direito de estar aqui', INT(10), 'quando testemunharmos o momento fatídico ocorrer.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(164), FLOAT(353.011962890625), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41593), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41159), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41196), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-363.10595703125), FLOAT(-9.523998260498047), FLOAT(-410.5780029296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.3989999294281006), FLOAT(-168.93896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6380000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-363.10595703125), FLOAT(-9.523998260498047), FLOAT(-410.5780029296875), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.943998336791992), FLOAT(-137.678955078125), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.744999885559082), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("sound_play_battle_bgmset", [INT(20), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(2.0), FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-363.722900390625), FLOAT(-10.859996795654297), FLOAT(-410.6099853515625), FLOAT(9.448997497558594)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-362.573974609375), FLOAT(-10.859996795654297), FLOAT(-410.35595703125), FLOAT(4.983999252319336)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-361.928955078125), FLOAT(-10.788997650146484), FLOAT(-412.8729248046875), FLOAT(356.9769287109375)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvArmed', FLOAT(-1.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlArmed', FLOAT(-1.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-364.06591796875), FLOAT(-9.803997039794922), FLOAT(-410.7269287109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.965000152587891), FLOAT(17.68199920654297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-364.1319580078125), FLOAT(-9.803997039794922), FLOAT(-410.6729736328125), INT(6), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-364.9869384765625), FLOAT(-10.843997955322266), FLOAT(-412.06494140625), FLOAT(16.302993774414062)])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiFEnd', INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(164), '<#E_0#M_0#B_0>', INT(11), INT(38056), 'E visto que todos parecem ter encontrado sua', INT(10), 'determinação, eu esperava pegar emprestada sua ajuda para', INT(10), 'determinar a nossa.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.22900390625), FLOAT(-9.39999771118164), FLOAT(-403.52197265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.864999771118164), FLOAT(42.0260009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0850000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvWait', FLOAT(-1.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvWait', FLOAT(-1.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvWait', FLOAT(-1.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed'])
    CallFunction("wait", [INT(2)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(38057), 'Entendo o que tá dizendo, mas esse não é um lugar onde', INT(10), 'você pode simplesmente entrar passeando.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.14892578125), FLOAT(-9.768997192382812), FLOAT(-403.1409912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.697999954223633), FLOAT(-9.59000015258789), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3439998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(23)])
    CallFunction("chr_face", [INT(17), '#E[3]#M_2#B_0'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(17), '<#L[6]#G[1]#M_2#B[4]>', INT(11), INT(38058), 'É verdade. As famílias das vítimas ainda não puderam', INT(10), 'visitar e lamentar por seus entes queridos também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(38059), 'É algo que tem incomodado a gente há um tempo', INT(10), 'também.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(18), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(18), '<#E[3#100w2[autoE2]]#M_2#B_0>', INT(11), INT(38060), 'Sim. Então, nesse sentido, acho que dá pra dizer que estamos no', INT(10), 'mesmo barco aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-361.22998046875), FLOAT(-9.696998596191406), FLOAT(-402.8399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.187000274658203), FLOAT(-5.461999893188477), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7019996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.6839599609375), FLOAT(-10.913997650146484), FLOAT(-401.22998046875), FLOAT(191.322998046875)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed'])
    CallFunction("chr_face", [INT(121), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(138), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(183), '#E_0#M_4#B_0'])
    CallFunction("chr_face", [INT(12612), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', INT(11), INT(38061), 'Hum... Não sei se entendi totalmente, mas', INT(10), 'vamos lutar para que vocês possam encarar o que vem pela frente.', INT(10), 'É isso?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_4#B_0>', INT(11), INT(38062), 'Bom, nesse caso, vou dar meu apoio!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_4#B[7]>', INT(11), INT(38063), 'De fato. Às vezes, algo assim é necessário', INT(10), 'para seguir em frente. Agradeço sua ajuda, Lapis.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-367.5489501953125), FLOAT(-9.420997619628906), FLOAT(-413.6429443359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.507999420166016), FLOAT(-130.99798583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.359999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(23)])
    CallFunction("CHR_LOOK_RESET", [INT(121), INT(0)])
    CallFunction("CHR_LOOK_RESET", [INT(138), INT(0)])
    CallFunction("CHR_LOOK_RESET", [INT(183), INT(0)])
    CallFunction("CHR_LOOK_RESET", [INT(12612), INT(0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-367.35498046875), FLOAT(-10.7969970703125), FLOAT(-414.0909423828125), FLOAT(308.1448974609375)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-368.0599365234375), FLOAT(-10.820999145507812), FLOAT(-415.2689208984375), FLOAT(308.199951171875)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-369.2669677734375), FLOAT(-10.673999786376953), FLOAT(-412.6129150390625), FLOAT(66.83798217773438)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-369.2030029296875), FLOAT(-10.729999542236328), FLOAT(-413.4969482421875), FLOAT(28.180999755859375)])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_look_chr", [INT(183), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(12612), INT(23), FLOAT(0.0)])
    CallFunction("chr_move_to", [INT(121), FLOAT(-367.6439208984375), FLOAT(-10.78799819946289), FLOAT(-413.864013671875), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(121), FLOAT(28.597999572753906), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_132"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(121), LoadResult(0)])

    Label("Loc_132")

    CallFunction("chr_move_to", [INT(138), FLOAT(-369.0089111328125), FLOAT(-10.772998809814453), FLOAT(-414.52294921875), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(138), FLOAT(30.518997192382812), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_133"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(138), LoadResult(0)])

    Label("Loc_133")

    CallFunction("chr_wait_turn", [INT(121)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvTemune', INT(-1)])
    Command("Cmd_text_06", [INT(121), '<#E_2#M_2#B_0>', INT(11), INT(38064), 'Por favor, me deixe testemunhar com meus próprios olhos também—', INT(10), 'para que eu possa preservar o Dingo em minhas memórias!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_turn", [INT(138)])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvGyu', INT(-1)])
    Command("Cmd_text_06", [INT(138), '<#E_2#M_2#B_0>', INT(11), INT(38065), 'Quero ver as coisas até o fim. Então, posso fazer', INT(10), 'um filme que não só respeite as vítimas, mas', INT(10), 'ajude outros a superar a tragédia.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-369.221923828125), FLOAT(-9.359996795654297), FLOAT(-412.990966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.039999008178711), FLOAT(-158.46099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.984999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-363.0439453125), FLOAT(-10.9219970703125), FLOAT(-401.6229248046875), FLOAT(183.49200439453125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-363.8629150390625), FLOAT(-10.9219970703125), FLOAT(-402.656982421875), FLOAT(176.23394775390625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-362.35498046875), FLOAT(-10.92300033569336), FLOAT(-403.4139404296875), FLOAT(187.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.4630126953125), FLOAT(-10.916999816894531), FLOAT(-401.5458984375), FLOAT(192.06097412109375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-360.9840087890625), FLOAT(-10.911998748779297), FLOAT(-402.909912109375), FLOAT(192.38397216796875)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-362.573974609375), FLOAT(-10.862998962402344), FLOAT(-410.35595703125), FLOAT(4.983999252319336)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-363.9439697265625), FLOAT(-10.861000061035156), FLOAT(-410.572998046875), FLOAT(9.448997497558594)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-363.23291015625), FLOAT(-10.604999542236328), FLOAT(-410.4749755859375), FLOAT(7.5)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-362.2469482421875), FLOAT(-10.452999114990234), FLOAT(-403.4259033203125), FLOAT(185.95196533203125)])
    CallFunction("CHR_LOOK_RESET", [INT(164), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(131), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(62), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(14), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(17), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(40000), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(40000), FLOAT(0.0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(131), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(164), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(14), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvRyoteMae', INT(-1)])
    Command("Cmd_text_06", [INT(12612), '<#E[3#250w2]#M_2#B_0>', INT(11), INT(38066), 'Talvez seja um pouco presunçoso representar', INT(10), 'Liberl por inteiro, mas também gostaria de estar', INT(10), 'ao lado dos outros aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(183), '<#E_2#M_4#B_0>', INT(11), INT(38067), 'E sei que sou do Império, mas estou aqui hoje', INT(10), 'como um membro orgulhoso da Thors!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-365.583984375), FLOAT(-10.056999206542969), FLOAT(-422.2449951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.568998336791992), FLOAT(161.21197509765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.953000068664551), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-365.4879150390625), FLOAT(-9.991996765136719), FLOAT(-422.2099609375), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.8339996337890625), FLOAT(159.218994140625), FLOAT(-0.0), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9600000381469727), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("CHR_ERASE", [INT(121)])
    CallFunction("CHR_ERASE", [INT(138)])
    CallFunction("CHR_ERASE", [INT(183)])
    CallFunction("CHR_ERASE", [INT(12612)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-364.5499267578125), FLOAT(-10.887996673583984), FLOAT(-413.888916015625), FLOAT(183.49200439453125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-365.368896484375), FLOAT(-10.893997192382812), FLOAT(-414.9229736328125), FLOAT(176.23394775390625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-363.8609619140625), FLOAT(-10.906997680664062), FLOAT(-415.679931640625), FLOAT(187.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-362.968994140625), FLOAT(-10.881999969482422), FLOAT(-413.81201171875), FLOAT(192.06097412109375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-362.489990234375), FLOAT(-10.885997772216797), FLOAT(-415.1759033203125), FLOAT(192.38397216796875)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-363.4349365234375), FLOAT(-10.930999755859375), FLOAT(-425.138916015625), FLOAT(356.9769287109375)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-366.492919921875), FLOAT(-10.9219970703125), FLOAT(-424.3309326171875), FLOAT(16.302993774414062)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-364.0799560546875), FLOAT(-10.931999206542969), FLOAT(-422.6219482421875), FLOAT(4.983999252319336)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.449951171875), FLOAT(-10.92599868774414), FLOAT(-422.8389892578125), FLOAT(9.448997497558594)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-364.8009033203125), FLOAT(-10.604999542236328), FLOAT(-422.3839111328125), FLOAT(7.5)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-363.8109130859375), FLOAT(-10.472000122070312), FLOAT(-415.6239013671875), FLOAT(187.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(17), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(18), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(23), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(24), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(173), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(131), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(164), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(62), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(14), INT(10), INT(1)])
    CallFunction("sound_play_se", [INT(41121), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3003), INT(500), INT(131), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(501), INT(164), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(502), INT(131), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(503), INT(164), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait", [subtract(FLOAT(1.0999999046325684), FLOAT(0.25))])
    CallFunction("chr_set_alpha", [INT(131), INT(0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_alpha", [INT(164), INT(0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-371.908935546875), FLOAT(-5.493000030517578), FLOAT(-430.6739501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.005000114440918), FLOAT(101.48898315429688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5289993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-371.9339599609375), FLOAT(-5.493000030517578), FLOAT(-430.794921875), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.005000114440918), FLOAT(101.48898315429688), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5289993286132812), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.099998474121094), INT(3), INT(3), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-358.3359375), FLOAT(-6.990999221801758), FLOAT(-432.14697265625), FLOAT(354.097900390625)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-373.011962890625), FLOAT(-6.708000183105469), FLOAT(-430.760986328125), FLOAT(15.92599868774414)])
    CallFunction("wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41121), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3003), INT(500), INT(131), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(501), INT(164), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(502), INT(131), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(503), INT(164), INT(0), FLOAT(0.0299999937415123), INT(0), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait", [subtract(FLOAT(1.0999999046325684), FLOAT(0.25))])
    CallFunction("chr_set_alpha", [INT(131), INT(1), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_alpha", [INT(164), INT(1), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), FLOAT(0.0), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(-364.31494140625), FLOAT(-9.577999114990234), FLOAT(-422.5819091796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.467998504638672), FLOAT(-128.64495849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2079997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(1)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_2#B_0>', INT(11), INT(38068), 'Nadia, Swin, Lapis. Peço desculpas, mas...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_6#B_0>', INT(11), INT(38069), '...não vou pegar leve!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(14), '<#E_8#M_0#B_0>', INT(11), INT(38070), 'Afinal, ESTAMOS enfrentando um Dominion de empunhadura', INT(10), 'dupla e o antigo governador-geral do Chanceler', INT(10), 'de Ferro e Sangue.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(14), '<#E_2#M_0#B_0>', INT(11), INT(38071), 'Vou enfrentá-los como se estivesse lutando contra o', INT(10), 'Quebrador de Juramentos. Ou talvez até o McBurn!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.847900390625), FLOAT(-9.329998016357422), FLOAT(-415.740966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.995998382568359), FLOAT(-4.878999710083008), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4519996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_turn_to_chr", [INT(164), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(131), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(164), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(131), LoadVar("VAR_0"), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_6#B_0>', INT(11), INT(38072), '<S5>Ei, vocês não acham que deviam pegar um', INT(10), 'pouco mais leve?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.971923828125), FLOAT(-9.27199935913086), FLOAT(-413.875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.090999603271484), FLOAT(34.57099914550781), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.311999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_4#B_0>', INT(11), INT(38073), 'Pessoalmente, sinto-me honrado pelo entusiasmo deles!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-365.2869873046875), FLOAT(-9.534000396728516), FLOAT(-415.177978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.180999755859375), FLOAT(20.66699981689453), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.234999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(38074), 'Eu não aceitaria de outra forma!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_4#B_0>', INT(11), INT(38075), 'RX, Borboleta Dourada — vamos nessa!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-364.6749267578125), FLOAT(-9.829998016357422), FLOAT(-418.3509521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.12999999523162842), FLOAT(-175.3919677734375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.091999053955078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-364.6749267578125), FLOAT(-9.829998016357422), FLOAT(-418.3509521484375), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.929999351501465), FLOAT(177.824951171875), FLOAT(3.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.091999053955078), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(10), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-364.4879150390625), FLOAT(-10.887996673583984), FLOAT(-413.8929443359375), FLOAT(183.49200439453125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-365.4749755859375), FLOAT(-10.893997192382812), FLOAT(-414.929931640625), FLOAT(176.23394775390625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-363.6669921875), FLOAT(-10.906997680664062), FLOAT(-415.7039794921875), FLOAT(187.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-362.968994140625), FLOAT(-10.881999969482422), FLOAT(-413.81201171875), FLOAT(192.06097412109375)])
    CallFunction("CHR_ERASE", [INT(173)])
    Command("Cmd_text_06", [INT(164), '<#E_2#M_2#B_0>', INT(11), INT(38076), 'Nesse caso, pessoal...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(131), '<#E_2#M_4#B_0>', INT(11), INT(38077), 'Que comece a batalha!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2f5e6
    set_current_function("EV_03B_18_00_END")
    add_struct(
	id = 181,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_EV_03B_18_00', UNDEF(0x0), 'btl_EV_03B_18_00', UNDEF(0x0)],
    )

#Instructions EV_03B_18_00_END

    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(0.0), INT(1)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_EV_03B_18_00', 'btl_EV_03B_18_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f637
    set_current_function("EV_03B_18_01_TURN_MARIELLE")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(-366.126953125), UNDEF(0x0), FLOAT(-10.904998779296875), UNDEF(0x0), FLOAT(-417.3948974609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(180.1619873046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_01_TURN_MARIELLE

    CallFunction("chr_move_to", [INT(65534), FLOAT(-366.126953125), FLOAT(-10.904998779296875), FLOAT(-417.3948974609375), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(65534), FLOAT(180.1619873046875), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_134"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(65534), LoadResult(0)])

    Label("Loc_134")

    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("chr_look_chr", [INT(65534), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvTemune', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f778
    set_current_function("EV_03B_18_01_TURN_GOTCH")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(-367.4739990234375), UNDEF(0x0), FLOAT(-10.85799789428711), UNDEF(0x0), FLOAT(-417.8739013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(133.60296630859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_01_TURN_GOTCH

    CallFunction("chr_move_to", [INT(65534), FLOAT(-367.4739990234375), FLOAT(-10.85799789428711), FLOAT(-417.8739013671875), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(65534), FLOAT(133.60296630859375), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_135"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(65534), LoadResult(0)])

    Label("Loc_135")

    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("chr_look_chr", [INT(65534), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvUdegumi', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f8b9
    set_current_function("EV_03B_18_01_TURN_MINT")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(-366.2659912109375), UNDEF(0x0), FLOAT(-10.888999938964844), UNDEF(0x0), FLOAT(-416.4339599609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(183.2969970703125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_01_TURN_MINT

    CallFunction("chr_move_to", [INT(65534), FLOAT(-366.2659912109375), FLOAT(-10.888999938964844), FLOAT(-416.4339599609375), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(65534), FLOAT(183.2969970703125), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_136"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(65534), LoadResult(0)])

    Label("Loc_136")

    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("chr_look_chr", [INT(65534), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvTekosiRyote', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f9fa
    set_current_function("EV_03B_18_01_TURN_LILA")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(-367.2919921875), UNDEF(0x0), FLOAT(-10.861000061035156), UNDEF(0x0), FLOAT(-416.8619384765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(159.21600341796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_01_TURN_LILA

    CallFunction("chr_move_to", [INT(65534), FLOAT(-367.2919921875), FLOAT(-10.861000061035156), FLOAT(-416.8619384765625), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(65534), FLOAT(159.21600341796875), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_137"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(65534), LoadResult(0)])

    Label("Loc_137")

    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("chr_look_chr", [INT(65534), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvRyoteMae', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2fb3b
    set_current_function("EV_03B_18_01_TURN_LUCREZIA")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(168.20697021484375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

#Instructions EV_03B_18_01_TURN_LUCREZIA

    CallFunction("chr_turn_to", [INT(65534), FLOAT(168.20697021484375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2', INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2fbb9
    set_current_function("EV_03B_18_01")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(844), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.552978515625), UNDEF(0x0), FLOAT(-10.225997924804688), UNDEF(0x0), FLOAT(-411.18994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8369998931884766), UNDEF(0x0), FLOAT(163.30499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.008999824523926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr9990', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(480), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(184), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaekagamiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E[9]#M_E#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E_8#M_E#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E[3]#M_E#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L[1]#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-364.48193359375), UNDEF(0x0), FLOAT(-10.885997772216797), UNDEF(0x0), FLOAT(-413.885986328125), UNDEF(0x0), FLOAT(183.49200439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-365.368896484375), UNDEF(0x0), FLOAT(-10.893997192382812), UNDEF(0x0), FLOAT(-414.9229736328125), UNDEF(0x0), FLOAT(176.23394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-363.8609619140625), UNDEF(0x0), FLOAT(-10.906997680664062), UNDEF(0x0), FLOAT(-415.679931640625), UNDEF(0x0), FLOAT(187.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-362.2958984375), UNDEF(0x0), FLOAT(-10.881999969482422), UNDEF(0x0), FLOAT(-414.9019775390625), UNDEF(0x0), FLOAT(192.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-358.7650146484375), UNDEF(0x0), FLOAT(-10.779998779296875), UNDEF(0x0), FLOAT(-413.3909912109375), UNDEF(0x0), FLOAT(212.1669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.490966796875), UNDEF(0x0), FLOAT(-10.923999786376953), UNDEF(0x0), FLOAT(-422.8319091796875), UNDEF(0x0), FLOAT(9.448997497558594), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-364.1329345703125), UNDEF(0x0), FLOAT(-10.931999206542969), UNDEF(0x0), FLOAT(-422.616943359375), UNDEF(0x0), FLOAT(4.983999252319336), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-362.77197265625), UNDEF(0x0), FLOAT(-10.918998718261719), UNDEF(0x0), FLOAT(-424.4559326171875), UNDEF(0x0), FLOAT(354.097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-367.29296875), UNDEF(0x0), FLOAT(-10.871997833251953), UNDEF(0x0), FLOAT(-424.8218994140625), UNDEF(0x0), FLOAT(17.98999786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-370.7799072265625), UNDEF(0x0), FLOAT(-10.52499771118164), UNDEF(0x0), FLOAT(-416.408935546875), UNDEF(0x0), FLOAT(117.2349853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-371.7369384765625), UNDEF(0x0), FLOAT(-10.305000305175781), UNDEF(0x0), FLOAT(-416.64892578125), UNDEF(0x0), FLOAT(95.98098754882812), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-370.9449462890625), UNDEF(0x0), FLOAT(-10.477996826171875), UNDEF(0x0), FLOAT(-415.115966796875), UNDEF(0x0), FLOAT(124.45498657226562), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-371.52490234375), UNDEF(0x0), FLOAT(-10.382999420166016), UNDEF(0x0), FLOAT(-415.5899658203125), UNDEF(0x0), FLOAT(136.09197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-364.8009033203125), UNDEF(0x0), FLOAT(-10.933998107910156), UNDEF(0x0), FLOAT(-422.3839111328125), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-364.27490234375), UNDEF(0x0), FLOAT(-10.905998229980469), UNDEF(0x0), FLOAT(-419.407958984375), UNDEF(0x0), FLOAT(187.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(41210), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65529), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.385009765625), UNDEF(0x0), FLOAT(-10.088996887207031), UNDEF(0x0), FLOAT(-418.6099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.36299991607666), UNDEF(0x0), FLOAT(-162.77996826171875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.154998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.385009765625), UNDEF(0x0), FLOAT(-10.088996887207031), UNDEF(0x0), FLOAT(-418.6099853515625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.025999069213867), UNDEF(0x0), FLOAT(-158.41400146484375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.154998779296875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38078), UNDEF(0x0), 'Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38079), UNDEF(0x0), "...And that's a wrap.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5036), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.23095703125), UNDEF(0x0), FLOAT(-9.794998168945312), UNDEF(0x0), FLOAT(-415.2769775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.9809999465942383), UNDEF(0x0), FLOAT(23.058998107910156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5409998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38080), UNDEF(0x0), '*pant* *pant*...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38081), UNDEF(0x0), 'That was too close... Like, WAY too close...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.8529052734375), UNDEF(0x0), FLOAT(-9.657997131347656), UNDEF(0x0), FLOAT(-416.179931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.196000099182129), UNDEF(0x0), FLOAT(44.44599914550781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38082), UNDEF(0x0), 'Knew you were a tough cookie, Rixia, but I had no', UNDEF(0x0), INT(10), UNDEF(0x0), 'idea the Golden Butterfly could go so hard...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.48095703125), UNDEF(0x0), FLOAT(-10.459999084472656), UNDEF(0x0), FLOAT(-422.3380126953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.069999694824219), UNDEF(0x0), FLOAT(106.260986328125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0089998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-362.64697265625), UNDEF(0x0), FLOAT(-10.928997039794922), UNDEF(0x0), FLOAT(-425.6629638671875), UNDEF(0x0), FLOAT(354.097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-364.4539794921875), UNDEF(0x0), FLOAT(-10.902000427246094), UNDEF(0x0), FLOAT(-426.179931640625), UNDEF(0x0), FLOAT(58.02899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38083), UNDEF(0x0), 'You as well. I can certainly see how you managed to', UNDEF(0x0), INT(10), UNDEF(0x0), 'bring the Faceless down.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38084), UNDEF(0x0), 'Well done, Swin, Nadia. And as for Lord Rufus...you', UNDEF(0x0), INT(10), UNDEF(0x0), 'were as strong as I had expected.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38085), UNDEF(0x0), "Please, there's no need for titles. Just like with your", UNDEF(0x0), INT(10), UNDEF(0x0), "breathtaking dances, I can tell you've reached new", UNDEF(0x0), INT(10), UNDEF(0x0), 'heights in combat as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.7509765625), UNDEF(0x0), FLOAT(-9.736000061035156), UNDEF(0x0), FLOAT(-424.81689453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.65999984741211), UNDEF(0x0), FLOAT(165.81597900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5369997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.8199462890625), UNDEF(0x0), FLOAT(-9.711997985839844), UNDEF(0x0), FLOAT(-424.8330078125), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.54800033569336), UNDEF(0x0), FLOAT(168.48297119140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5409998893737793), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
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
	array2 = [INT(62), UNDEF(0x0)],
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
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-364.1329345703125), UNDEF(0x0), FLOAT(-10.931999206542969), UNDEF(0x0), FLOAT(-422.616943359375), UNDEF(0x0), FLOAT(4.983999252319336), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-363.85595703125), UNDEF(0x0), FLOAT(-10.933998107910156), UNDEF(0x0), FLOAT(-419.572998046875), UNDEF(0x0), FLOAT(185.35595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.490966796875), UNDEF(0x0), FLOAT(-10.924999237060547), UNDEF(0x0), FLOAT(-422.8319091796875), UNDEF(0x0), FLOAT(9.448997497558594), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-365.2779541015625), UNDEF(0x0), FLOAT(-10.92599868774414), UNDEF(0x0), FLOAT(-421.5499267578125), UNDEF(0x0), FLOAT(189.32696533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70216', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70216', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-362.4739990234375), UNDEF(0x0), FLOAT(-10.775997161865234), UNDEF(0x0), FLOAT(-423.8380126953125), UNDEF(0x0), FLOAT(194.72900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-362.6510009765625), UNDEF(0x0), FLOAT(-10.775997161865234), UNDEF(0x0), FLOAT(-424.510009765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-363.2760009765625), UNDEF(0x0), FLOAT(-10.928997039794922), UNDEF(0x0), FLOAT(-425.5499267578125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(29.509994506835938), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKatatedakiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(131), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.68798828125), UNDEF(0x0), FLOAT(-9.6719970703125), UNDEF(0x0), FLOAT(-424.865966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.664997100830078), UNDEF(0x0), FLOAT(22.20299530029297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.594999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[1#80w0[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38086), UNDEF(0x0), 'Agreed! Everyone was so impressive.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(164), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38087), UNDEF(0x0), 'Especially you two! Your support techniques were', UNDEF(0x0), INT(10), UNDEF(0x0), 'simply impeccable!', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.73291015625), UNDEF(0x0), FLOAT(-9.527999877929688), UNDEF(0x0), FLOAT(-425.5299072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.7179994583129883), UNDEF(0x0), FLOAT(-121.3499755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7149996757507324), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38088), UNDEF(0x0), "Ahaha... Not that I don't appreciate the compliment,", UNDEF(0x0), INT(10), UNDEF(0x0), "but I've still got a long ways to go.", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38089), UNDEF(0x0), 'Maybe I should have had Cao to teach me, and not', UNDEF(0x0), INT(10), UNDEF(0x0), 'just Bàbà and Yéye...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38090), UNDEF(0x0), "You were amazing as well, Lapis. I believe I've come", UNDEF(0x0), INT(10), UNDEF(0x0), 'to understand how you were so capable of sealing', UNDEF(0x0), INT(10), UNDEF(0x0), 'away the divine lightning.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38091), UNDEF(0x0), "But that's beside the point. I suppose we must now", UNDEF(0x0), INT(10), UNDEF(0x0), 'step aside, yes?', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.950927734375), UNDEF(0x0), FLOAT(-10.155998229980469), UNDEF(0x0), FLOAT(-422.281982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.391998291015625), UNDEF(0x0), FLOAT(-37.05699157714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8409998416900635), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.9139404296875), UNDEF(0x0), FLOAT(-10.118999481201172), UNDEF(0x0), FLOAT(-422.2559814453125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.6719970703125), UNDEF(0x0), FLOAT(-33.76899719238281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8550000190734863), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70210', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70211', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70211', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 180,
	nb_sth1 = 0x0,
	array2 = [INT(41018), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.8089599609375), UNDEF(0x0), FLOAT(-9.638999938964844), UNDEF(0x0), FLOAT(-421.39697265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8420000076293945), UNDEF(0x0), FLOAT(-146.53594970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9249999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.927978515625), UNDEF(0x0), FLOAT(-9.638999938964844), UNDEF(0x0), FLOAT(-421.3099365234375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.160999298095703), UNDEF(0x0), FLOAT(-152.64398193359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9249999523162842), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.599998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-364.0198974609375), UNDEF(0x0), FLOAT(-10.933998107910156), UNDEF(0x0), FLOAT(-421.3218994140625), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.012939453125), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(-421.6029052734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.048999786376953), UNDEF(0x0), FLOAT(57.22099304199219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8319997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.490966796875), UNDEF(0x0), FLOAT(-10.924999237060547), UNDEF(0x0), FLOAT(-422.8319091796875), UNDEF(0x0), FLOAT(357.6949462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-364.239013671875), UNDEF(0x0), FLOAT(-10.931999206542969), UNDEF(0x0), FLOAT(-423.1529541015625), UNDEF(0x0), FLOAT(321.5458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38092), UNDEF(0x0), "Come on, there's no need for there to be winners", UNDEF(0x0), INT(10), UNDEF(0x0), "and losers here. We're glad we got the chance to", UNDEF(0x0), INT(10), UNDEF(0x0), 'test ourselves against such skilled fighters.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38093), UNDEF(0x0), 'And plus, I still owe you for helping me get S back.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38094), UNDEF(0x0), '...Aaand I guess all that training you gave me.', UNDEF(0x0), INT(10), UNDEF(0x0), "Thanks, 'big sis.'", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.5599365234375), UNDEF(0x0), FLOAT(-9.496997833251953), UNDEF(0x0), FLOAT(-422.5509033203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.09099999070167542), UNDEF(0x0), FLOAT(126.01797485351562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.49399995803833), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-362.64697265625), UNDEF(0x0), FLOAT(-10.91299819946289), UNDEF(0x0), FLOAT(-425.6629638671875), UNDEF(0x0), FLOAT(319.5289306640625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-363.2769775390625), UNDEF(0x0), FLOAT(-10.928997039794922), UNDEF(0x0), FLOAT(-425.5469970703125), UNDEF(0x0), FLOAT(10.786998748779297), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38095), UNDEF(0x0), "Oh, please. I know I'm far more of an 'auntie' to the", UNDEF(0x0), INT(10), UNDEF(0x0), 'likes of you.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38096), UNDEF(0x0), "Thank you. I can see you've both grown much", UNDEF(0x0), INT(10), UNDEF(0x0), 'stronger.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-364.388916015625), UNDEF(0x0), FLOAT(-9.363998413085938), UNDEF(0x0), FLOAT(-419.97998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.245999336242676), UNDEF(0x0), FLOAT(35.407989501953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.056999683380127), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.3629150390625), UNDEF(0x0), FLOAT(-10.924999237060547), UNDEF(0x0), FLOAT(-422.9049072265625), UNDEF(0x0), FLOAT(357.6949462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-363.8699951171875), UNDEF(0x0), FLOAT(-10.932998657226562), UNDEF(0x0), FLOAT(-421.5), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-365.7359619140625), UNDEF(0x0), FLOAT(-10.924999237060547), UNDEF(0x0), FLOAT(-421.5389404296875), UNDEF(0x0), FLOAT(166.2149658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-364.3509521484375), UNDEF(0x0), FLOAT(-10.930999755859375), UNDEF(0x0), FLOAT(-423.096923828125), UNDEF(0x0), FLOAT(321.5458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-362.969970703125), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-417.781982421875), UNDEF(0x0), FLOAT(192.10894775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-363.2989501953125), UNDEF(0x0), FLOAT(-10.9219970703125), UNDEF(0x0), FLOAT(-419.3179931640625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-364.3009033203125), UNDEF(0x0), FLOAT(-10.933998107910156), UNDEF(0x0), FLOAT(-419.2769775390625), UNDEF(0x0), FLOAT(186.989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-364.3919677734375), UNDEF(0x0), FLOAT(-10.935997009277344), UNDEF(0x0), FLOAT(-419.805908203125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38097), UNDEF(0x0), "Anyway, I think it's about time we put this issue", UNDEF(0x0), INT(10), UNDEF(0x0), 'to rest.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1#600w0[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38098), UNDEF(0x0), "And by that, I mean we're all ready to face whatever's", UNDEF(0x0), INT(10), UNDEF(0x0), "coming head on. Wouldn't you agree?", UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(164), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-363.06298828125), UNDEF(0x0), FLOAT(-9.539997100830078), UNDEF(0x0), FLOAT(-425.491943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8929996490478516), UNDEF(0x0), FLOAT(142.9329833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7789998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-370.4759521484375), UNDEF(0x0), FLOAT(-7.614999771118164), UNDEF(0x0), FLOAT(-465.493896484375), UNDEF(0x0), FLOAT(7.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38099), UNDEF(0x0), 'Sounds right to me.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(164), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(164), UNDEF(0x0), '<#E[1#270w8[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38100), UNDEF(0x0), 'I am grateful for your generosity. And now, I can', UNDEF(0x0), INT(10), UNDEF(0x0), 'finally pay my respects.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.531982421875), UNDEF(0x0), FLOAT(-9.9219970703125), UNDEF(0x0), FLOAT(-418.1129150390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.354000091552734), UNDEF(0x0), FLOAT(-171.15997314453125), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.323999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-365.302978515625), UNDEF(0x0), FLOAT(-9.770999908447266), UNDEF(0x0), FLOAT(-418.1429443359375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.96299934387207), UNDEF(0x0), FLOAT(-173.657958984375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.342998504638672), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-363.1400146484375), UNDEF(0x0), FLOAT(-10.933998107910156), UNDEF(0x0), FLOAT(-419.2469482421875), UNDEF(0x0), FLOAT(189.3079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-362.447998046875), UNDEF(0x0), FLOAT(-10.916999816894531), UNDEF(0x0), FLOAT(-418.781982421875), UNDEF(0x0), FLOAT(192.1009521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-364.1749267578125), UNDEF(0x0), FLOAT(-10.932998657226562), UNDEF(0x0), FLOAT(-421.3009033203125), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-364.5), UNDEF(0x0), FLOAT(-10.930999755859375), UNDEF(0x0), FLOAT(-423.074951171875), UNDEF(0x0), FLOAT(330.6729736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), FLOAT(-365.3629150390625), UNDEF(0x0), FLOAT(-10.927997589111328), UNDEF(0x0), FLOAT(-422.9049072265625), UNDEF(0x0), FLOAT(352.69189453125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-366.8829345703125), UNDEF(0x0), FLOAT(-10.904998779296875), UNDEF(0x0), FLOAT(-417.0419921875), UNDEF(0x0), FLOAT(115.0260009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-368.208984375), UNDEF(0x0), FLOAT(-10.85799789428711), UNDEF(0x0), FLOAT(-417.7249755859375), UNDEF(0x0), FLOAT(101.38800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-366.89892578125), UNDEF(0x0), FLOAT(-10.888999938964844), UNDEF(0x0), FLOAT(-415.43896484375), UNDEF(0x0), FLOAT(147.52197265625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-368.846923828125), UNDEF(0x0), FLOAT(-10.861000061035156), UNDEF(0x0), FLOAT(-416.6429443359375), UNDEF(0x0), FLOAT(97.99398803710938), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(187.06298828125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(243.6109619140625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(188.6669921875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_01_TURN_LUCREZIA', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(121), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_01_TURN_MARIELLE', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(138), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_01_TURN_GOTCH', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(183), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_01_TURN_MINT', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_18_01_TURN_LILA', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-360.5499267578125), UNDEF(0x0), FLOAT(-9.440998077392578), UNDEF(0x0), FLOAT(-496.450927734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.13899999856948853), UNDEF(0x0), FLOAT(167.33294677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.097000122070312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.197998046875), UNDEF(0x0), FLOAT(-9.194000244140625), UNDEF(0x0), FLOAT(-496.5789794921875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2209997177124023), UNDEF(0x0), FLOAT(170.22296142578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.099998474121094), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 184,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-366.12890625), UNDEF(0x0), FLOAT(-10.904998779296875), UNDEF(0x0), FLOAT(-418.7349853515625), UNDEF(0x0), FLOAT(180.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-367.0709228515625), UNDEF(0x0), FLOAT(-10.864997863769531), UNDEF(0x0), FLOAT(-418.1429443359375), UNDEF(0x0), FLOAT(133.60296630859375), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-366.5269775390625), UNDEF(0x0), FLOAT(-10.902000427246094), UNDEF(0x0), FLOAT(-416.04296875), UNDEF(0x0), FLOAT(183.2969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-367.2889404296875), UNDEF(0x0), FLOAT(-10.859996795654297), UNDEF(0x0), FLOAT(-416.8629150390625), UNDEF(0x0), FLOAT(159.21600341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-367.2449951171875), UNDEF(0x0), FLOAT(-9.42300033569336), UNDEF(0x0), FLOAT(-417.1549072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.114999771118164), UNDEF(0x0), FLOAT(20.019996643066406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2799997329711914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), 'Lila', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12612), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38101), UNDEF(0x0), 'With your permission, I, too, would like to offer a', UNDEF(0x0), INT(10), UNDEF(0x0), 'prayer. Particularly as a citizen of Liberl.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(183), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38102), UNDEF(0x0), "Maybe I should've brought some flowers...", UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-366.2149658203125), UNDEF(0x0), FLOAT(-9.548999786376953), UNDEF(0x0), FLOAT(-418.930908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.518999099731445), UNDEF(0x0), FLOAT(-25.797996520996094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0850000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-366.263916015625), UNDEF(0x0), FLOAT(-10.902000427246094), UNDEF(0x0), FLOAT(-416.4359130859375), UNDEF(0x0), FLOAT(183.2969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-367.2889404296875), UNDEF(0x0), FLOAT(-10.859996795654297), UNDEF(0x0), FLOAT(-416.8629150390625), UNDEF(0x0), FLOAT(159.21600341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-363.1400146484375), UNDEF(0x0), FLOAT(-10.916999816894531), UNDEF(0x0), FLOAT(-419.2469482421875), UNDEF(0x0), FLOAT(177.88897705078125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-361.867919921875), UNDEF(0x0), FLOAT(-10.904998779296875), UNDEF(0x0), FLOAT(-418.5469970703125), UNDEF(0x0), FLOAT(210.79998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(138), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38103), UNDEF(0x0), 'Think we should let the families of the victims leave', UNDEF(0x0), INT(10), UNDEF(0x0), 'flowers before any of us do. And considering the', UNDEF(0x0), INT(10), UNDEF(0x0), 'place is still blocked off...', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E[9#200w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38104), UNDEF(0x0), 'Right... But we can at least offer prayers.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.833984375), UNDEF(0x0), FLOAT(-9.326000213623047), UNDEF(0x0), FLOAT(-419.3399658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.045000076293945), UNDEF(0x0), FLOAT(67.02899169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9689998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-362.2340087890625), UNDEF(0x0), FLOAT(-10.904998779296875), UNDEF(0x0), FLOAT(-419.1619873046875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 169,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38105), UNDEF(0x0), 'Well, then, everyone. We should press on now.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-362.1739501953125), UNDEF(0x0), FLOAT(-9.243000030517578), UNDEF(0x0), FLOAT(-419.304931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.906000137329102), UNDEF(0x0), FLOAT(36.22898864746094), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1079998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38106), UNDEF(0x0), 'Into the remains of what was once the most beautiful', UNDEF(0x0), INT(10), UNDEF(0x0), 'village in all the Republic—Creil Village.', UNDEF(0x0)],
    )

    add_struct(
	id = 188,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 182,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_18_01

    CallFunction("EVENT_BEGIN", [INT(844)])
    CallFunction("camera_lookat", [FLOAT(-363.552978515625), FLOAT(-10.225997924804688), FLOAT(-411.18994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.8369998931884766), FLOAT(163.30499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.008999824523926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(14), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(131), '', '', INT(0)])
    CallFunction("chr_create", [INT(138), '', '', INT(0)])
    CallFunction("chr_create", [INT(164), '', '', INT(0)])
    CallFunction("chr_create", [INT(183), '', '', INT(0)])
    CallFunction("chr_create", [INT(12612), '', '', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [INT(40000), 'chr9990', '', or1(INT(8), INT(4))])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr9990', '', or1(INT(8), INT(4))])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(14), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(138), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(164), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(183), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12612), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("flag", [INT(480)])
    JumpWhenFalse("Loc_125", isfalse(LoadResult(0)))
    CallFunction("QuestAddSP", [INT(184), INT(3)])

    Label("Loc_125")

    Command("SetAnimation", [INT(12612), INT(2), 'AniEvRyoteMaeLoop', INT(0)])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(14), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(62), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvKatatedakiLoop', INT(0)])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvMaekagamiLoop', INT(0)])
    CallFunction("chr_face", [INT(131), '#E[9]#M_E#B_0'])
    CallFunction("chr_face", [INT(164), '#E_8#M_E#B_0'])
    CallFunction("chr_face", [INT(62), '#E[3]#M_E#B_0'])
    CallFunction("chr_face", [INT(14), '#E_8#M_2#B_0'])
    CallFunction("PARTY_SETARM", [INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvBtlWeak', INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L[1]#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E[3]#M_2#B_0'])
    CallFunction("wait", [INT(0)])
    CallFunction("CHR_ERASE", [INT(40000)])
    CallFunction("CHR_ERASE", [LoadVar("VAR_0")])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-364.48193359375), FLOAT(-10.885997772216797), FLOAT(-413.885986328125), FLOAT(183.49200439453125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-365.368896484375), FLOAT(-10.893997192382812), FLOAT(-414.9229736328125), FLOAT(176.23394775390625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-363.8609619140625), FLOAT(-10.906997680664062), FLOAT(-415.679931640625), FLOAT(187.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-362.2958984375), FLOAT(-10.881999969482422), FLOAT(-414.9019775390625), FLOAT(192.06097412109375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-358.7650146484375), FLOAT(-10.779998779296875), FLOAT(-413.3909912109375), FLOAT(212.1669921875)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.490966796875), FLOAT(-10.923999786376953), FLOAT(-422.8319091796875), FLOAT(9.448997497558594)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-364.1329345703125), FLOAT(-10.931999206542969), FLOAT(-422.616943359375), FLOAT(4.983999252319336)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-362.77197265625), FLOAT(-10.918998718261719), FLOAT(-424.4559326171875), FLOAT(354.097900390625)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-367.29296875), FLOAT(-10.871997833251953), FLOAT(-424.8218994140625), FLOAT(17.98999786376953)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-370.7799072265625), FLOAT(-10.52499771118164), FLOAT(-416.408935546875), FLOAT(117.2349853515625)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-371.7369384765625), FLOAT(-10.305000305175781), FLOAT(-416.64892578125), FLOAT(95.98098754882812)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-370.9449462890625), FLOAT(-10.477996826171875), FLOAT(-415.115966796875), FLOAT(124.45498657226562)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-371.52490234375), FLOAT(-10.382999420166016), FLOAT(-415.5899658203125), FLOAT(136.09197998046875)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-364.8009033203125), FLOAT(-10.933998107910156), FLOAT(-422.3839111328125), FLOAT(7.5)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-364.27490234375), FLOAT(-10.905998229980469), FLOAT(-419.407958984375), FLOAT(187.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(41210)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(65529), INT(10), INT(1)])
    CallFunction("chr_look_chr", [INT(121), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(138), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(183), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(12612), LoadVar("VAR_0"), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(131), INT(-20), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(164), INT(-10), INT(0), FLOAT(0.0)])
    CallFunction("camera_lookat", [FLOAT(-364.385009765625), FLOAT(-10.088996887207031), FLOAT(-418.6099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.36299991607666), FLOAT(-162.77996826171875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.154998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-364.385009765625), FLOAT(-10.088996887207031), FLOAT(-418.6099853515625), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.025999069213867), FLOAT(-158.41400146484375), FLOAT(-3.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.154998779296875), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(1)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvBtlDead', INT(0), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvBtlDead', INT(0), FLOAT(0.5)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(14), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_look_dir", [INT(17), INT(30), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(18), INT(50), INT(0), FLOAT(0.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    Command("Cmd_text_06", [INT(121), '<#E_0#M_0#B_0>', INT(11), INT(38078), 'Ah...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(138), '<#E_0#M_0#B_0>', INT(11), INT(38079), '...E é isso aí.'])
    CallFunction("wait_prompt", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5036), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(-365.23095703125), FLOAT(-9.794998168945312), FLOAT(-415.2769775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.9809999465942383), FLOAT(23.058998107910156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5409998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("chr_look_dir", [INT(17), INT(60), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(17), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(38080), '*uf* *uf*...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(18), INT(80), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_2#B_0>', INT(11), INT(38081), 'Essa foi por pouco... Tipo, MUITO pouco...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.8529052734375), FLOAT(-9.657997131347656), FLOAT(-416.179931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.196000099182129), FLOAT(44.44599914550781), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(40), INT(1)])
    CallFunction("chr_look_dir", [INT(23), INT(20), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_2#B_0>', INT(11), INT(38082), 'Sabia que você era durona, Rixia, mas não tinha', INT(10), 'ideia que a Borboleta Dourada pegava tão pesado...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-365.48095703125), FLOAT(-10.459999084472656), FLOAT(-422.3380126953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.069999694824219), FLOAT(106.260986328125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0089998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-362.64697265625), FLOAT(-10.928997039794922), FLOAT(-425.6629638671875), FLOAT(354.097900390625)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-364.4539794921875), FLOAT(-10.902000427246094), FLOAT(-426.179931640625), FLOAT(58.02899169921875)])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(17), INT(3), 'AniDetachWeapon'])
    Command("SetAnimation", [INT(18), INT(3), 'AniDetachWeapon'])
    Command("SetAnimation", [INT(23), INT(3), 'AniDetachWeapon'])
    Command("SetAnimation", [INT(24), INT(3), 'AniDetachWeapon'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(14), INT(15), INT(0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(14), '<#E_0#M_0#B_0>', INT(11), INT(38083), 'Vocês também. Consigo ver claramente como conseguiram', INT(10), 'derrubar os Sem Rosto.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(62), INT(20), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_2#B_0>', INT(11), INT(38084), 'Muito bem, Swin, Nadia. E quanto a você, Lorde Rufus... você', INT(10), 'foi tão forte quanto eu esperava.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_A#B_0>', INT(11), INT(38085), 'Por favor, não há necessidade de títulos. Assim como suas', INT(10), 'danças de tirar o fôlego, vejo que você alcançou novos', INT(10), 'patamares no combate também.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.7509765625), FLOAT(-9.736000061035156), FLOAT(-424.81689453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.65999984741211), FLOAT(165.81597900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5369997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-362.8199462890625), FLOAT(-9.711997985839844), FLOAT(-424.8330078125), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.54800033569336), FLOAT(168.48297119140625), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5409998893737793), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(2), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(15), INT(1)])
    CallFunction("CHR_ERASE", [INT(14)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(62)])
    CallFunction("CHR_ERASE", [INT(23)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(121)])
    CallFunction("CHR_ERASE", [INT(138)])
    CallFunction("CHR_ERASE", [INT(183)])
    CallFunction("CHR_ERASE", [INT(12612)])
    CallFunction("chr_face", [INT(23), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_A#B_0'])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("CHR_SHOW", [INT(131)])
    CallFunction("CHR_SHOW", [INT(164)])
    CallFunction("chr_look_dir", [INT(62), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-364.1329345703125), FLOAT(-10.931999206542969), FLOAT(-422.616943359375), FLOAT(4.983999252319336)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-363.85595703125), FLOAT(-10.933998107910156), FLOAT(-419.572998046875), FLOAT(185.35595703125)])
    CallFunction("chr_look_chr", [INT(17), INT(62), FLOAT(0.0)])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("chr_look_dir", [INT(14), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.490966796875), FLOAT(-10.924999237060547), FLOAT(-422.8319091796875), FLOAT(9.448997497558594)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-365.2779541015625), FLOAT(-10.92599868774414), FLOAT(-421.5499267578125), FLOAT(189.32696533203125)])
    CallFunction("chr_look_chr", [INT(18), INT(14), FLOAT(0.0)])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEv70216', INT(0), INT(1)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEv70216', INT(0), INT(1)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(18), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(14), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(18), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(14), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-362.4739990234375), FLOAT(-10.775997161865234), FLOAT(-423.8380126953125), FLOAT(194.72900390625)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-362.6510009765625), FLOAT(-10.775997161865234), FLOAT(-424.510009765625), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_138"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(173), LoadResult(0)])

    Label("Loc_138")

    CallFunction("chr_move_to", [INT(164), FLOAT(-363.2760009765625), FLOAT(-10.928997039794922), FLOAT(-425.5499267578125), FLOAT(1.0), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("chr_set_move_end_turn", [INT(164), FLOAT(29.509994506835938), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_139"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(164), LoadResult(0)])

    Label("Loc_139")

    CallFunction("chr_face", [INT(164), '#E_2#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(164), INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(164), INT(173), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(131), '#E_8#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(131), INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(131), INT(173), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvKatatedakiEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(164)])
    CallFunction("chr_wait_move", [INT(173)])
    CallFunction("chr_look_chr", [INT(173), INT(131), FLOAT(0.2999999523162842)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-362.68798828125), FLOAT(-9.6719970703125), FLOAT(-424.865966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.664997100830078), FLOAT(22.20299530029297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.594999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(173), '#E[1]#M_0#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E[1#80w0[autoE0]]#M_0#B_0>', INT(11), INT(38086), 'Concordo! Todos foram tão impressionantes.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(173), INT(164), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyote', INT(-1)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_0#B_0>', INT(11), INT(38087), 'Especialmente vocês duas! Suas técnicas de suporte foram', INT(10), 'simplesmente impecáveis!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.73291015625), FLOAT(-9.527999877929688), FLOAT(-425.5299072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.7179994583129883), FLOAT(-121.3499755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7149996757507324), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.599998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(131), '<#E[9]#M_A#B_0>', INT(11), INT(38088), 'Ahaha... Não que eu não aprecie o elogio,', INT(10), 'mas ainda tenho um longo caminho pela frente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(131), '<#E_8#M_A#B_0>', INT(11), INT(38089), 'Talvez eu devesse ter pedido pro Cao me ensinar, e não', INT(10), 'só o Bàbà e o Yéye...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(164), '<#E[1]#M_0#B_0>', INT(11), INT(38090), 'Você foi incrível também, Lapis. Acredito que comecei', INT(10), 'a entender como você foi capaz de selar', INT(10), 'o relâmpago divino.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(164), '<#E_2#M_2#B_0>', INT(11), INT(38091), 'Mas isso não vem ao caso. Suponho que devemos', INT(10), 'sair do caminho agora, sim?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.950927734375), FLOAT(-10.155998229980469), FLOAT(-422.281982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-21.391998291015625), FLOAT(-37.05699157714844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8409998416900635), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-363.9139404296875), FLOAT(-10.118999481201172), FLOAT(-422.2559814453125), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.6719970703125), FLOAT(-33.76899719238281), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8550000190734863), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("CHR_ERASE", [INT(131)])
    CallFunction("CHR_ERASE", [INT(164)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(62)])
    CallFunction("chr_move_to_chr_pos", [INT(17), INT(62), INT(0), INT(0), FLOAT(0.6999998092651367), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_140"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(17), LoadResult(0)])

    Label("Loc_140")

    CallFunction("chr_wait_move", [INT(17)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEv70210', INT(-1), INT(1)])
    CallFunction("chr_wait_animeclip", [INT(17), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEv70211', INT(-1), INT(1)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEv70211', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("sound_play_se", [INT(41018), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-364.8089599609375), FLOAT(-9.638999938964844), FLOAT(-421.39697265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8420000076293945), FLOAT(-146.53594970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9249999523162842), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-364.927978515625), FLOAT(-9.638999938964844), FLOAT(-421.3099365234375), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.160999298095703), FLOAT(-152.64398193359375), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9249999523162842), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.599998474121094), INT(3), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(62)])
    CallFunction("CHR_SHOW", [INT(14)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-364.0198974609375), FLOAT(-10.933998107910156), FLOAT(-421.3218994140625), FLOAT(230.0)])
    CallFunction("chr_set_animeclip_speed", [INT(18), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(14), FLOAT(1.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-365.012939453125), FLOAT(-9.569999694824219), FLOAT(-421.6029052734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.048999786376953), FLOAT(57.22099304199219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8319997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.490966796875), FLOAT(-10.924999237060547), FLOAT(-422.8319091796875), FLOAT(357.6949462890625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-364.239013671875), FLOAT(-10.931999206542969), FLOAT(-423.1529541015625), FLOAT(321.5458984375)])
    CallFunction("chr_look_chr", [INT(14), INT(18), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(62), INT(17), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(62)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvTekosi', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(17), '<#E[1]#M_A#B_0>', INT(11), INT(38092), 'Qual é, não precisa ter vencedores', INT(10), 'e perdedores aqui. Estamos felizes pela chance de', INT(10), 'nos testar contra lutadores tão habilidosos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiF', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(18), '<#E_0#M_0#B_0>', INT(11), INT(38093), 'E além disso, ainda te devo uma por me ajudar a ter o S de volta.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_0#B_0>', INT(11), INT(38094), '...Eee acho que por todo aquele treino que você me deu.', INT(10), "Valeu, 'maninha'."])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-365.5599365234375), FLOAT(-9.496997833251953), FLOAT(-422.5509033203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.09099999070167542), FLOAT(126.01797485351562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.49399995803833), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-362.64697265625), FLOAT(-10.91299819946289), FLOAT(-425.6629638671875), FLOAT(319.5289306640625)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-363.2769775390625), FLOAT(-10.928997039794922), FLOAT(-425.5469970703125), FLOAT(10.786998748779297)])
    CallFunction("chr_look_chr", [INT(131), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(164), INT(23), FLOAT(0.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvWait', INT(0), INT(1)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(14), '<#E[1]#M_0#B_0>', INT(11), INT(38095), "Ah, por favor. Sei que sou muito mais uma 'tia' pra", INT(10), 'gente como você.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62), '<#E_0#M_A#B_0>', INT(11), INT(38096), 'Obrigada. Posso ver que ambos ficaram muito', INT(10), 'mais fortes.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-364.388916015625), FLOAT(-9.363998413085938), FLOAT(-419.97998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.245999336242676), FLOAT(35.407989501953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.056999683380127), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.3629150390625), FLOAT(-10.924999237060547), FLOAT(-422.9049072265625), FLOAT(357.6949462890625)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-363.8699951171875), FLOAT(-10.932998657226562), FLOAT(-421.5), FLOAT(230.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-365.7359619140625), FLOAT(-10.924999237060547), FLOAT(-421.5389404296875), FLOAT(166.2149658203125)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-364.3509521484375), FLOAT(-10.930999755859375), FLOAT(-423.096923828125), FLOAT(321.5458984375)])
    CallFunction("CHR_SHOW", [INT(14)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("CHR_SHOW", [INT(62)])
    CallFunction("CHR_SHOW", [INT(23)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_SHOW", [INT(121)])
    CallFunction("CHR_SHOW", [INT(138)])
    CallFunction("CHR_SHOW", [INT(183)])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("CHR_SHOW", [INT(131)])
    CallFunction("CHR_SHOW", [INT(164)])
    CallFunction("CHR_SHOW", [INT(12612)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-362.969970703125), FLOAT(-10.9219970703125), FLOAT(-417.781982421875), FLOAT(192.10894775390625)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-363.2989501953125), FLOAT(-10.9219970703125), FLOAT(-419.3179931640625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_141"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(17), LoadResult(0)])

    Label("Loc_141")

    CallFunction("chr_set_pos", [INT(23), FLOAT(-364.3009033203125), FLOAT(-10.933998107910156), FLOAT(-419.2769775390625), FLOAT(186.989990234375)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-364.3919677734375), FLOAT(-10.935997009277344), FLOAT(-419.805908203125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_142"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(17), LoadResult(0)])

    Label("Loc_142")

    CallFunction("chr_wait_move", [INT(23)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(38097), 'Enfim, acho que já tá na hora de encerrarmos', INT(10), 'esse assunto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1#600w0[autoE0]]#M_0#B_0>', INT(11), INT(38098), 'E com isso, quero dizer que estamos prontos pra encarar o que', INT(10), 'vier de frente. Não concordam?'])
    CallFunction("wait", [INT(6)])
    CallFunction("chr_look_chr", [INT(23), INT(164), FLOAT(0.5999999046325684)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-363.06298828125), FLOAT(-9.539997100830078), FLOAT(-425.491943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.8929996490478516), FLOAT(142.9329833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7789998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-370.4759521484375), FLOAT(-7.614999771118164), FLOAT(-465.493896484375), FLOAT(7.5)])
    Command("Cmd_text_06", [INT(131), '<#E[1]#M_0#B_0>', INT(11), INT(38099), 'Parece certo pra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(131), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(164), INT(2), 'AniEvTemuneEnd'])
    Command("Cmd_text_06", [INT(164), '<#E[1#270w8[autoE8]]#M_0#B_0>', INT(11), INT(38100), 'Sou grata por sua generosidade. E agora, posso', INT(10), 'finalmente prestar minhas homenagens.'])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-365.531982421875), FLOAT(-9.9219970703125), FLOAT(-418.1129150390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.354000091552734), FLOAT(-171.15997314453125), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.323999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-365.302978515625), FLOAT(-9.770999908447266), FLOAT(-418.1429443359375), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.96299934387207), FLOAT(-173.657958984375), FLOAT(-2.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.342998504638672), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(500), INT(0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-363.1400146484375), FLOAT(-10.933998107910156), FLOAT(-419.2469482421875), FLOAT(189.3079833984375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-362.447998046875), FLOAT(-10.916999816894531), FLOAT(-418.781982421875), FLOAT(192.1009521484375)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-364.1749267578125), FLOAT(-10.932998657226562), FLOAT(-421.3009033203125), FLOAT(230.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-364.5), FLOAT(-10.930999755859375), FLOAT(-423.074951171875), FLOAT(330.6729736328125)])
    CallFunction("chr_set_pos", [INT(14), FLOAT(-365.3629150390625), FLOAT(-10.927997589111328), FLOAT(-422.9049072265625), FLOAT(352.69189453125)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-366.8829345703125), FLOAT(-10.904998779296875), FLOAT(-417.0419921875), FLOAT(115.0260009765625)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-368.208984375), FLOAT(-10.85799789428711), FLOAT(-417.7249755859375), FLOAT(101.38800048828125)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-366.89892578125), FLOAT(-10.888999938964844), FLOAT(-415.43896484375), FLOAT(147.52197265625)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-368.846923828125), FLOAT(-10.861000061035156), FLOAT(-416.6429443359375), FLOAT(97.99398803710938)])
    CallFunction("chr_turn_to", [INT(62), FLOAT(187.06298828125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(131), FLOAT(243.6109619140625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(164), FLOAT(188.6669921875), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_system_03", [INT(14), INT(0), 'EV_03B_18_01_TURN_LUCREZIA'])
    Command("Cmd_system_03", [INT(121), INT(0), 'EV_03B_18_01_TURN_MARIELLE'])
    Command("Cmd_system_03", [INT(138), INT(0), 'EV_03B_18_01_TURN_GOTCH'])
    Command("Cmd_system_03", [INT(183), INT(0), 'EV_03B_18_01_TURN_MINT'])
    Command("Cmd_system_03", [INT(12612), INT(0), 'EV_03B_18_01_TURN_LILA'])
    CallFunction("chr_look_chr", [INT(14), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(62), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(131), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(164), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(17), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(18), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(23), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(24), INT(40000), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(173), INT(40000), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvWait2', INT(-1)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvHuan', INT(-1)])
    CallFunction("chr_face", [INT(121), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(138), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(183), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12612), '#E_2#M_2#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-360.5499267578125), FLOAT(-9.440998077392578), FLOAT(-496.450927734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.13899999856948853), FLOAT(167.33294677734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.097000122070312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-361.197998046875), FLOAT(-9.194000244140625), FLOAT(-496.5789794921875), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.2209997177124023), FLOAT(170.22296142578125), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.099998474121094), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("terminate", [INT(14), INT(0)])
    CallFunction("terminate", [INT(121), INT(0)])
    CallFunction("terminate", [INT(138), INT(0)])
    CallFunction("terminate", [INT(183), INT(0)])
    CallFunction("terminate", [INT(12612), INT(0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-366.12890625), FLOAT(-10.904998779296875), FLOAT(-418.7349853515625), FLOAT(180.1619873046875)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-367.0709228515625), FLOAT(-10.864997863769531), FLOAT(-418.1429443359375), FLOAT(133.60296630859375)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-366.5269775390625), FLOAT(-10.902000427246094), FLOAT(-416.04296875), FLOAT(183.2969970703125)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-367.2889404296875), FLOAT(-10.859996795654297), FLOAT(-416.8629150390625), FLOAT(159.21600341796875)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-367.2449951171875), FLOAT(-9.42300033569336), FLOAT(-417.1549072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.114999771118164), FLOAT(20.019996643066406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2799997329711914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("CHR_ERASE", [INT(138)])
    CallFunction("chr_set_display_name", [INT(12612), 'Lila'])
    Command("Cmd_text_06", [INT(12612), '<#E[1]#M_2#B_0>', INT(11), INT(38101), 'Com sua permissão, eu também gostaria de oferecer uma', INT(10), 'oração. Particularmente como cidadã de Liberl.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(12612), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(183), INT(2), 'AniEvTekosiRyoteEnd', INT(-1)])
    Command("Cmd_text_06", [INT(183), '<#E_8#M_2#B_0>', INT(11), INT(38102), 'Talvez eu devesse ter trazido algumas flores...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-366.2149658203125), FLOAT(-9.548999786376953), FLOAT(-418.930908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.518999099731445), FLOAT(-25.797996520996094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0850000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-366.263916015625), FLOAT(-10.902000427246094), FLOAT(-416.4359130859375), FLOAT(183.2969970703125)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-367.2889404296875), FLOAT(-10.859996795654297), FLOAT(-416.8629150390625), FLOAT(159.21600341796875)])
    CallFunction("chr_reset_dynamic_bone", [INT(183), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(12612), INT(10), INT(1)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-363.1400146484375), FLOAT(-10.916999816894531), FLOAT(-419.2469482421875), FLOAT(177.88897705078125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-361.867919921875), FLOAT(-10.904998779296875), FLOAT(-418.5469970703125), FLOAT(210.79998779296875)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("CHR_SHOW", [INT(138)])
    Command("Cmd_text_06", [INT(138), '<#E_2#M_2#B_0>', INT(11), INT(38103), 'Acho que devemos deixar as famílias das vítimas colocarem', INT(10), 'flores antes de nós. E considerando que o', INT(10), 'lugar ainda está bloqueado...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(121), '<#E[9#200w2[autoE2]]#M_2#B_0>', INT(11), INT(38104), 'Certo... Mas podemos ao menos oferecer orações.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.833984375), FLOAT(-9.326000213623047), FLOAT(-419.3399658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.045000076293945), FLOAT(67.02899169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9689998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-362.2340087890625), FLOAT(-10.904998779296875), FLOAT(-419.1619873046875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_143"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(173), LoadResult(0)])

    Label("Loc_143")

    Command("SetAnimation", [INT(23), INT(2), 'AniEvWait2End', INT(-1), INT(1)])
    CallFunction("chr_wait_move", [INT(24)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(24), INT(-10), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', INT(11), INT(38105), 'Bem, então, pessoal. Devemos seguir em frente agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-362.1739501953125), FLOAT(-9.243000030517578), FLOAT(-419.304931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.906000137329102), FLOAT(36.22898864746094), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1079998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(5.0), FLOAT(0.0), INT(3)])
    CallFunction("DOF_ON", [INT(2), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(24), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', INT(11), INT(38106), 'Para as ruínas do que já foi a vila mais bonita', INT(10), 'de toda a República — Vila Creil.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x33f75
    set_current_function("EV_03B_18_01_END")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['chr5324_10s', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = ['chr5316_10s', UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(9105), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(9110), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(9118), UNDEF(0x0)],
    )

    add_struct(
	id = 170,
	nb_sth1 = 0x0,
	array2 = [INT(9123), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_18_01_END

    CallFunction("SHOW_EYECATCH", [INT(0)])
    CallFunction("btl_unlock_enemy_note_flag", ['chr5324_10s'])
    CallFunction("btl_unlock_enemy_note_flag", ['chr5316_10s'])
    CallFunction("reset_flag", [INT(9105)])
    CallFunction("reset_flag", [INT(9110)])
    CallFunction("reset_flag", [INT(9118)])
    CallFunction("reset_flag", [INT(9123)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3402c
    set_current_function("EV_03B_24_04")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(855), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-385.304931640625), UNDEF(0x0), FLOAT(-7.852998733520508), UNDEF(0x0), FLOAT(-416.406005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.336997985839844), UNDEF(0x0), FLOAT(-98.30999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.158998489379883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3etc_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'ef_obj_a305', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e45evt06', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'M_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-384.907958984375), UNDEF(0x0), FLOAT(-9.614997863769531), UNDEF(0x0), FLOAT(-416.9039306640625), UNDEF(0x0), FLOAT(264.0509033203125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(-384.43798828125), UNDEF(0x0), FLOAT(-9.71999740600586), UNDEF(0x0), FLOAT(-414.6839599609375), UNDEF(0x0), FLOAT(250.84698486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(-384.721923828125), UNDEF(0x0), FLOAT(-9.666000366210938), UNDEF(0x0), FLOAT(-416.1029052734375), UNDEF(0x0), FLOAT(261.00390625), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(-385.305908203125), UNDEF(0x0), FLOAT(-9.604999542236328), UNDEF(0x0), FLOAT(-415.4249267578125), UNDEF(0x0), FLOAT(251.47296142578125), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(-383.9449462890625), UNDEF(0x0), FLOAT(-9.682998657226562), UNDEF(0x0), FLOAT(-417.3759765625), UNDEF(0x0), FLOAT(272.7908935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-390.001953125), UNDEF(0x0), FLOAT(-5.797998428344727), UNDEF(0x0), FLOAT(-417.093994140625), UNDEF(0x0), FLOAT(78.61099243164062), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619937896728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.453998565673828), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(41210), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(246), UNDEF(0x0), 'sound.PlayVoiceCountdownK3Wom2', UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-384.7919921875), UNDEF(0x0), FLOAT(-8.28499984741211), UNDEF(0x0), FLOAT(-415.5869140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.036998748779297), UNDEF(0x0), FLOAT(17.04999542236328), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9159998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-384.77099609375), UNDEF(0x0), FLOAT(-8.169998168945312), UNDEF(0x0), FLOAT(-415.3289794921875), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.816999435424805), UNDEF(0x0), FLOAT(14.96999740600586), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9159998893737793), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(121.85800170898438), UNDEF(0x0), FLOAT(358.708984375), UNDEF(0x0), FLOAT(1903.0927734375), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(121.85800170898438), UNDEF(0x0), FLOAT(358.708984375), UNDEF(0x0), FLOAT(1903.0927734375), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(138), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(121.85800170898438), UNDEF(0x0), FLOAT(358.708984375), UNDEF(0x0), FLOAT(1903.0927734375), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(121.85800170898438), UNDEF(0x0), FLOAT(358.708984375), UNDEF(0x0), FLOAT(1903.0927734375), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(121.85800170898438), UNDEF(0x0), FLOAT(358.708984375), UNDEF(0x0), FLOAT(1903.0927734375), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 177,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 176,
	nb_sth1 = 0x0,
	array2 = [FLOAT(121.85800170898438), UNDEF(0x0), FLOAT(358.708984375), UNDEF(0x0), FLOAT(1903.0927734375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-384.7769775390625), UNDEF(0x0), FLOAT(-8.411998748779297), UNDEF(0x0), FLOAT(-415.846923828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.94300079345703), UNDEF(0x0), FLOAT(171.0899658203125), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6040000915527344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-384.721923828125), UNDEF(0x0), FLOAT(-8.356998443603516), UNDEF(0x0), FLOAT(-415.699951171875), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.502998352050781), UNDEF(0x0), FLOAT(169.3299560546875), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.929999351501465), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 173,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 175,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), FLOAT(9.514999389648438), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(13.864997863769531), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(138), UNDEF(0x0), FLOAT(5.534999847412109), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), FLOAT(12.37099838256836), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(12612), UNDEF(0x0), FLOAT(8.481998443603516), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 187,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_24_04

    CallFunction("EVENT_BEGIN", [INT(855)])
    CallFunction("camera_lookat", [FLOAT(-385.304931640625), FLOAT(-7.852998733520508), FLOAT(-416.406005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.336997985839844), FLOAT(-98.30999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.158998489379883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3etc_04', INT(1)])
    CallFunction("chr_create", [INT(164), '', '', INT(0)])
    CallFunction("chr_create", [INT(131), '', '', INT(0)])
    CallFunction("chr_create", [INT(138), '', '', INT(0)])
    CallFunction("chr_create", [INT(183), '', '', INT(0)])
    CallFunction("chr_create", [INT(12612), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'ef_obj_a305', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'e45evt06', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(164), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(138), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(183), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12612), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40801), INT(8)])
    CallFunction("chr_set_flag", [INT(40802), INT(8)])
    CallFunction("CHR_ERASE", [INT(40802)])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvRyoteMaeLoop', INT(0)])
    CallFunction("chr_face", [INT(131), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(138), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(164), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(183), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12612), '#E_2#M_2#B_0'])
    CallFunction("chr_create_joint_controller", [INT(40801), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40801), 'world', FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_monitor", [INT(40801), 'M_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_register_monitor_chr", [INT(40801), INT(40802), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(500), INT(40801), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'world', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-384.907958984375), FLOAT(-9.614997863769531), FLOAT(-416.9039306640625), FLOAT(264.0509033203125)])
    CallFunction("chr_set_pos", [INT(138), FLOAT(-384.43798828125), FLOAT(-9.71999740600586), FLOAT(-414.6839599609375), FLOAT(250.84698486328125)])
    CallFunction("chr_set_pos", [INT(164), FLOAT(-384.721923828125), FLOAT(-9.666000366210938), FLOAT(-416.1029052734375), FLOAT(261.00390625)])
    CallFunction("chr_set_pos", [INT(183), FLOAT(-385.305908203125), FLOAT(-9.604999542236328), FLOAT(-415.4249267578125), FLOAT(251.47296142578125)])
    CallFunction("chr_set_pos", [INT(12612), FLOAT(-383.9449462890625), FLOAT(-9.682998657226562), FLOAT(-417.3759765625), FLOAT(272.7908935546875)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-390.001953125), FLOAT(-5.797998428344727), FLOAT(-417.093994140625), FLOAT(78.61099243164062)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(-0.0), FLOAT(-0.0), FLOAT(-0.0), FLOAT(0.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(131), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(138), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(164), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(183), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(12612), INT(40801), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [INT(40801), INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat_chr2", [INT(40802), '', FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_rotate_chr", [INT(40802), FLOAT(0.0), FLOAT(180.0), FLOAT(0.0), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_distance", [FLOAT(22.0), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_fov", [FLOAT(15.619937896728516), FLOAT(0.0), INT(3), LoadVar("VAR_0")])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(4.453998565673828), FLOAT(3.799999237060547), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(41210)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(246), 'sound.PlayVoiceCountdownK3Wom2', FLOAT(-7.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-384.7919921875), FLOAT(-8.28499984741211), FLOAT(-415.5869140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.036998748779297), FLOAT(17.04999542236328), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9159998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-384.77099609375), FLOAT(-8.169998168945312), FLOAT(-415.3289794921875), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.816999435424805), FLOAT(14.96999740600586), FLOAT(3.0), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9159998893737793), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("CHR_ERASE", [INT(131)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("chr_face", [INT(164), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(164), FLOAT(121.85800170898438), FLOAT(358.708984375), FLOAT(1903.0927734375), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(138), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(138), FLOAT(121.85800170898438), FLOAT(358.708984375), FLOAT(1903.0927734375), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(138), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_face", [INT(131), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(131), FLOAT(121.85800170898438), FLOAT(358.708984375), FLOAT(1903.0927734375), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvTekosiEnd'])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_face", [INT(183), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(183), FLOAT(121.85800170898438), FLOAT(358.708984375), FLOAT(1903.0927734375), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_face", [INT(12612), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(12612), FLOAT(121.85800170898438), FLOAT(358.708984375), FLOAT(1903.0927734375), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(12612), INT(2), 'AniEvRyoteMaeEnd'])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(1.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(1000.0), FLOAT(1.0), INT(3)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(121.85800170898438), FLOAT(358.708984375), FLOAT(1903.0927734375), FLOAT(1.0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-384.7769775390625), FLOAT(-8.411998748779297), FLOAT(-415.846923828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.94300079345703), FLOAT(171.0899658203125), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6040000915527344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-384.721923828125), FLOAT(-8.356998443603516), FLOAT(-415.699951171875), INT(6), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.502998352050781), FLOAT(169.3299560546875), FLOAT(5.0), INT(6), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.929999351501465), INT(6), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("CHR_SHOW", [INT(131)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_turn_to", [INT(164), FLOAT(9.514999389648438), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_turn_to", [INT(131), FLOAT(13.864997863769531), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_turn_to", [INT(138), FLOAT(5.534999847412109), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [INT(183), FLOAT(12.37099838256836), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_turn_to", [INT(12612), FLOAT(8.481998443603516), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x35101
    set_current_function("EV_03B_24_04_END")
    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_24_04_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35125
    set_current_function("ST_Other_Road")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9066), UNDEF(0x0), FLOAT(207.54595947265625), UNDEF(0x0)],
    )

#Instructions ST_Other_Road

    CallFunction("ST_PLAY", [INT(9066), FLOAT(207.54595947265625), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3514f
    set_current_function("AV_03B_0012")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0012_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0012_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(461), UNDEF(0x0)],
    )

#Instructions AV_03B_0012

    CallFunction("map_event_box_set_enable", ['AV_03B_0012_1', INT(0)])
    CallFunction("map_event_box_set_enable", ['AV_03B_0012_2', INT(0)])
    CallFunction("avoice_play", [INT(461), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x351a9
    set_current_function("AV_03B_0012_1")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions AV_03B_0012_1

    CallFunction("AV_03B_0012", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x351c1
    set_current_function("AV_03B_0012_2")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions AV_03B_0012_2

    CallFunction("AV_03B_0012", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x351d9
    set_current_function("AV_03B_0013")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0013', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(462), UNDEF(0x0)],
    )

#Instructions AV_03B_0013

    CallFunction("map_event_box_set_enable", ['AV_03B_0013', INT(0)])
    CallFunction("avoice_play", [INT(462), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35218
    set_current_function("AV_03B_0014")
    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0014_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0014_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0014_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(463), UNDEF(0x0)],
    )

#Instructions AV_03B_0014

    CallFunction("map_event_box_set_enable", ['AV_03B_0014_1', INT(0)])
    CallFunction("map_event_box_set_enable", ['AV_03B_0014_2', INT(0)])
    CallFunction("map_event_box_set_enable", ['AV_03B_0014_3', INT(0)])
    CallFunction("avoice_play", [INT(463), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3528d
    set_current_function("AV_03B_0014_1")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions AV_03B_0014_1

    CallFunction("AV_03B_0014", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x352a5
    set_current_function("AV_03B_0014_2")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions AV_03B_0014_2

    CallFunction("AV_03B_0014", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x352bd
    set_current_function("AV_03B_0014_3")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions AV_03B_0014_3

    CallFunction("AV_03B_0014", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()