from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "c1210",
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
	name= "CHR_HEAD_AROUND_L",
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
	name= "CHR_LOOK_RESET",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842)],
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
	name= "Gaya_A_110",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_A_111",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "IS_PARTY_IN_1P",
	input_args  = [UNDEF(0x1), UNDEF(0x5)],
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
	name= "OBJECT_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OBJ_DOOR_ANI",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "OBJ_SET_CHR_POS",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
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
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_01_10_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_01_10_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02C_05_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02C_05_01_END",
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
	name= "TALK_BEGIN",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(4.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TALK_BEGIN_CAM",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)],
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
	name= "TK_ISABELL",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_JOE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MAJA",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_0",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_ISABELL",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_JOE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_MAJA",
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
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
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
	name= "chr_info",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_wait_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "flag",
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
	name= "map_wait_delay_load",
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
#original file addr: 0x7bc0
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
#original file addr: 0x7bd2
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
#original file addr: 0x7be8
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
#original file addr: 0x7c12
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
#original file addr: 0x7c2d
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
#original file addr: 0x7c52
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
#original file addr: 0x7c72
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
#original file addr: 0x7c8d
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
#original file addr: 0x7cc1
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
#original file addr: 0x7cdc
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
#original file addr: 0x7d06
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
#original file addr: 0x7d1c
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
#original file addr: 0x7d4b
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
#original file addr: 0x7d7a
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
#original file addr: 0x7d9f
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
#original file addr: 0x7dc4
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
#original file addr: 0x7de9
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
#original file addr: 0x7e0e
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
#original file addr: 0x7e24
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
#original file addr: 0x7e31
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
#original file addr: 0x7e6a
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
#original file addr: 0x7e80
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
#original file addr: 0x7e8d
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
#original file addr: 0x7ea3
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
#original file addr: 0x7ebe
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
#original file addr: 0x7ee8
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
#original file addr: 0x7f0d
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
#original file addr: 0x7f32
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
#original file addr: 0x7f4d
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
#original file addr: 0x7f72
    set_current_function("chr_info")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_info

    Command("Cmd_characters_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f89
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
#original file addr: 0x7fa4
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
#original file addr: 0x7fbf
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
#original file addr: 0x7ff3
    set_current_function("EMO_PA")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8032
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8071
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
#original file addr: 0x8083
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
#original file addr: 0x809a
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
#original file addr: 0x80c4
    set_current_function("TALK_BEGIN_CAM")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkBeginCam', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TALK_BEGIN_CAM

    CallFunctionFromAnotherScript("system", "OnTalkBeginCam", [LoadVar("PARAM_2"), INT(0), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x80f3
    set_current_function("TALK_END")
    add_struct(
	id = 59,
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
#original file addr: 0x813c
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
#original file addr: 0x815b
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
#original file addr: 0x817a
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
#original file addr: 0x81a1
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
#original file addr: 0x81b9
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
#original file addr: 0x81dd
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
#original file addr: 0x81fd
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
#original file addr: 0x8206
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
#original file addr: 0x8213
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
#original file addr: 0x8233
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
#original file addr: 0x827b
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
#original file addr: 0x8296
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
#original file addr: 0x82cc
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
#original file addr: 0x8302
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
#original file addr: 0x8338
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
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
#original file addr: 0x8381
    set_current_function("PARTY_FACE")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_FACE

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_2", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(0), LoadVar("PARAM_0")])

    Label("Loc_2")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_3", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(15), LoadVar("PARAM_0")])

    Label("Loc_3")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_4", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(1), LoadVar("PARAM_0")])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_5", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(2), LoadVar("PARAM_0")])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_6", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(3), LoadVar("PARAM_0")])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_7", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(6), LoadVar("PARAM_0")])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_8", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(4), LoadVar("PARAM_0")])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_9", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(10), LoadVar("PARAM_0")])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_10", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(5), LoadVar("PARAM_0")])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_11", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(11), LoadVar("PARAM_0")])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(9), LoadVar("PARAM_0")])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(8), LoadVar("PARAM_0")])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(63), LoadVar("PARAM_0")])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(62), LoadVar("PARAM_0")])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_16", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(107), LoadVar("PARAM_0")])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_17", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(12), LoadVar("PARAM_0")])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_18", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(13), LoadVar("PARAM_0")])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(7), LoadVar("PARAM_0")])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_20", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(14), LoadVar("PARAM_0")])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_21", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(112), LoadVar("PARAM_0")])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_22", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(159), LoadVar("PARAM_0")])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_23", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(17), LoadVar("PARAM_0")])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_24", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(18), LoadVar("PARAM_0")])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_25", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(19), LoadVar("PARAM_0")])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_26", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(149), LoadVar("PARAM_0")])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_27", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(151), LoadVar("PARAM_0")])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_28", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(152), LoadVar("PARAM_0")])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_29", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(20), LoadVar("PARAM_0")])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_30", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(22), LoadVar("PARAM_0")])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_31", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(21), LoadVar("PARAM_0")])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_32", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(169), LoadVar("PARAM_0")])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_33", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(23), LoadVar("PARAM_0")])

    Label("Loc_33")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_34", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(24), LoadVar("PARAM_0")])

    Label("Loc_34")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_35", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(173), LoadVar("PARAM_0")])

    Label("Loc_35")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_36", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(183), LoadVar("PARAM_0")])

    Label("Loc_36")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_37", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(121), LoadVar("PARAM_0")])

    Label("Loc_37")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8f5c
    set_current_function("CHR_DISABLE")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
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
#original file addr: 0x8f9b
    set_current_function("OBJ_DOOR_ANI")
    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'door.Open', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'door.Close', UNDEF(0x0)],
    )

#Instructions OBJ_DOOR_ANI

    CallFunction("map_obj_play_animeclip", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0), INT(0)])
    JumpWhenFalse("Loc_38", or3(equal(LoadVar("PARAM_1"), 'open1'), equal(LoadVar("PARAM_1"), 'open2')))
    Command("Cmd_map_14", [LoadVar("PARAM_2"), 'door.Open'])
    JUMP('Loc_39')

    Label("Loc_38")

    JumpWhenFalse("Loc_39", or3(equal(LoadVar("PARAM_1"), 'close1'), equal(LoadVar("PARAM_1"), 'close2')))
    Command("Cmd_map_14", [LoadVar("PARAM_2"), 'door.Close'])

    Label("Loc_39")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9033
    set_current_function("OBJ_SET_CHR_POS")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions OBJ_SET_CHR_POS

    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(3)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(9)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("map_obj_set_pos", [LoadVar("PARAM_1"), LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])
    CallFunction("map_obj_set_rot", [LoadVar("PARAM_1"), INT(0), LoadVar("VAR_5"), INT(0)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9122
    set_current_function("IS_PARTY_IN_1P")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions IS_PARTY_IN_1P

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(9024))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_1"), INT(1)))
    AssignVar("VAR_3", INT(9011))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_40")

    JumpWhenFalse("Loc_42", equal(LoadVar("PARAM_1"), INT(2)))
    AssignVar("VAR_3", INT(9012))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_1"), INT(3)))
    AssignVar("VAR_3", INT(9013))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("PARAM_1"), INT(6)))
    AssignVar("VAR_3", INT(9014))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(LoadVar("PARAM_1"), INT(4)))
    AssignVar("VAR_3", INT(9015))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("PARAM_1"), INT(10)))
    AssignVar("VAR_3", INT(9016))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("PARAM_1"), INT(5)))
    AssignVar("VAR_3", INT(9017))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("PARAM_1"), INT(19)))
    AssignVar("VAR_3", INT(9023))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_41')

    Label("Loc_48")

    AssignVar("VAR_3", 'パーティ離脱判定が設定されていないキャラです')
    POP2(1)
    AssignVar("VAR_3", INT(0))
    SAVERESULT(0)
    Return()

    Label("Loc_41")

    CallFunction("flag", [LoadVar("VAR_2")])
    JumpWhenFalse("Loc_49", isfalse(LoadResult(0)))
    JumpWhenFalse("Loc_50", equal(LoadVar2("PARAM_0"), INT(65535)))
    AssignVar("VAR_3", LoadVar("PARAM_1"))
    WriteAtIndex("VAR_3", index="PARAM_0")

    Label("Loc_50")

    AssignVar("VAR_3", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_49")

    AssignVar("VAR_3", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x929b
    set_current_function("Init")
    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = ['t_npc_c1210', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_c1210'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x92b9
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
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
#original file addr: 0x92ef
    set_current_function("LPST_setting")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = ['go_d1500', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = ['go_d1500', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("map_event_box_set_enable", ['go_d1500', INT(0)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_51", LoadResult(0))

    Label("Loc_51")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x932f
    set_current_function("OBJECT_setting")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_52", LoadResult(0))

    Label("Loc_52")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9354
    set_current_function("TK_npc_setting_MAJA")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32209), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_MAJA

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    JUMP('Loc_54')

    Label("Loc_53")

    CallFunction("flag", [INT(32209)])
    JumpWhenFalse("Loc_55", LoadResult(0))
    JUMP('Loc_54')

    Label("Loc_55")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_56", LoadResult(0))
    JUMP('Loc_54')

    Label("Loc_56")

    CallFunction("flag", [INT(32083)])
    JumpWhenFalse("Loc_57", LoadResult(0))
    JUMP('Loc_54')

    Label("Loc_57")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_54", LoadResult(0))

    Label("Loc_54")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x93fd
    set_current_function("TK_npc_setting_ISABELL")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = ['g06isu02', UNDEF(0x0), INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(33662), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11130), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_ISABELL

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_58", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_58")

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_60", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_60")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_61", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_61")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_59", LoadResult(0))
    CallFunction("OBJ_SET_CHR_POS", ['g06isu02', INT(11133)])
    CallFunction("flag", [INT(33662)])
    JumpWhenFalse("Loc_62", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_62")

    CallFunction("chr_look_chr", [INT(65534), INT(11130), INT(0)])

    Label("Loc_59")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x94e2
    set_current_function("TK_npc_setting_JOE")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32209), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_JOE

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_63", LoadResult(0))
    JUMP('Loc_64')

    Label("Loc_63")

    CallFunction("flag", [INT(32209)])
    JumpWhenFalse("Loc_65", LoadResult(0))
    JUMP('Loc_64')

    Label("Loc_65")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_66", LoadResult(0))
    JUMP('Loc_64')

    Label("Loc_66")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_64", LoadResult(0))
    CallFunction("chr_look_chr", [INT(65534), INT(11133), INT(0)])

    Label("Loc_64")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x958b
    set_current_function("TK_mobnpc_setting_0")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32209), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_0

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_67", LoadResult(0))
    CallFunction("chr_look_chr", [INT(65534), INT(15001), INT(0)])
    JUMP('Loc_68')

    Label("Loc_67")

    CallFunction("flag", [INT(32209)])
    JumpWhenFalse("Loc_69", LoadResult(0))
    JUMP('Loc_68')

    Label("Loc_69")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_70", LoadResult(0))
    JUMP('Loc_68')

    Label("Loc_70")

    CallFunction("flag", [INT(32083)])
    JumpWhenFalse("Loc_71", LoadResult(0))
    JUMP('Loc_68')

    Label("Loc_71")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_68", LoadResult(0))

    Label("Loc_68")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9655
    set_current_function("TK_mobnpc_setting_1")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32209), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_1

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_72", LoadResult(0))
    CallFunction("chr_look_chr", [INT(65534), INT(15000), INT(0)])
    JUMP('Loc_73')

    Label("Loc_72")

    CallFunction("flag", [INT(32209)])
    JumpWhenFalse("Loc_74", LoadResult(0))
    JUMP('Loc_73')

    Label("Loc_74")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_75", LoadResult(0))
    JUMP('Loc_73')

    Label("Loc_75")

    CallFunction("flag", [INT(32083)])
    JumpWhenFalse("Loc_76", LoadResult(0))
    JUMP('Loc_73')

    Label("Loc_76")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_73", LoadResult(0))

    Label("Loc_73")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x971f
    set_current_function("TK_MAJA")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Phew. I hadn't expected to take care of so many", UNDEF(0x0), INT(10), UNDEF(0x0), 'people...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Honestly, when I first came to the Blacklight', UNDEF(0x0), INT(10), UNDEF(0x0), "District, I can't say I had any strong feelings about", UNDEF(0x0), INT(10), UNDEF(0x0), 'the place. Or its people, for that matter.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "...After all, to build no ties, keep no debts—that's", UNDEF(0x0), INT(10), UNDEF(0x0), 'how vagrants survive in this world.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But I guess things are a bit different now. Though', UNDEF(0x0), INT(10), UNDEF(0x0), 'Isabelle offering to give me a cut of the profit', UNDEF(0x0), INT(10), UNDEF(0x0), "certainly doesn't hurt, either...", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Speaking of which—purchase some of my herbs and I', UNDEF(0x0), INT(10), UNDEF(0x0), 'might be willing to offer some first aid to Arkride', UNDEF(0x0), INT(10), UNDEF(0x0), 'Solutions as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'No need to worry about things here. The kingpin', UNDEF(0x0), INT(10), UNDEF(0x0), 'trusted me enough to ask that I help with the injured,', UNDEF(0x0), INT(10), UNDEF(0x0), "and I'll make sure I deliver.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Isabelle even gave me few quick tips on administering', UNDEF(0x0), INT(10), UNDEF(0x0), "some more specialized first aid. Let me know if you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'interested, all right?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32209), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The people here helped me escape the fighting.', UNDEF(0x0), INT(10), UNDEF(0x0), "Without them, I don't know if I would've made it", UNDEF(0x0), INT(10), UNDEF(0x0), 'out alive...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "That's why I've been doing everything I can to ease", UNDEF(0x0), INT(10), UNDEF(0x0), 'their pain—even if only temporarily. One good turn', UNDEF(0x0), INT(10), UNDEF(0x0), "deserves another, y'know?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Guess it was a good idea to start stockpiling my herbs', UNDEF(0x0), INT(10), UNDEF(0x0), 'after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "...Be careful out there, everyone. Those people aren't", UNDEF(0x0), INT(10), UNDEF(0x0), 'in their right minds.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32083), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MAJA

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_77", LoadResult(0))
    CallFunction("flag", [INT(151)])
    JumpWhenFalse("Loc_78", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Ufa. Não esperava ter que cuidar de tanta', INT(10), 'gente...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Sinceramente, quando vim para o Distrito Blacklight', INT(10), 'pela primeira vez, não posso dizer que tinha sentimentos', INT(10), 'fortes pelo lugar. Ou pelo seu povo, aliás.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', '...Afinal, não criar laços, não ter dívidas—é assim', INT(10), 'que vagabundos sobrevivem neste mundo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Mas acho que as coisas estão um pouco diferentes agora.', INT(10), 'Embora a Isabelle oferecendo me dar uma parte do lucro', INT(10), 'certamente não seja ruim, também...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Falando nisso—comprem algumas das minhas ervas e eu', INT(10), 'talvez esteja disposta a oferecer primeiros socorros', INT(10), 'à Soluções Arkride também.'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(151)])
    JUMP('Loc_79')

    Label("Loc_78")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Não precisam se preocupar com as coisas aqui. O chefão', INT(10), 'confiou em mim o bastante pra pedir ajuda com os feridos,', INT(10), 'e vou garantir que eu cumpra o combinado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'A Isabelle até me deu umas dicas rápidas de como aplicar', INT(10), 'primeiros socorros mais especializados. Me avisem se', INT(10), 'estiverem interessados, beleza?'])
    CallFunction("wait_prompt", [])

    Label("Loc_79")

    JUMP('Loc_80')

    Label("Loc_77")

    CallFunction("flag", [INT(32209)])
    JumpWhenFalse("Loc_81", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'O pessoal aqui me ajudou a escapar da luta.', INT(10), 'Sem eles, não sei se eu teria conseguido', INT(10), 'sair dessa com vida...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'É por isso que tô fazendo o possível pra aliviar', INT(10), 'a dor deles—mesmo que só temporariamente. Uma mão', INT(10), 'lava a outra, sabe como é?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Acho que foi uma boa ideia começar a estocar minhas ervas', INT(10), 'no fim das contas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', '...Tomem cuidado por aí, pessoal. Aquela gente não tá', INT(10), 'batendo bem da cabeça.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_80')

    Label("Loc_81")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_82", LoadResult(0))
    JUMP('Loc_80')

    Label("Loc_82")

    CallFunction("flag", [INT(32083)])
    JumpWhenFalse("Loc_83", LoadResult(0))
    JUMP('Loc_80')

    Label("Loc_83")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_80", LoadResult(0))

    Label("Loc_80")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9ae6
    set_current_function("TK_JOE")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32209), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32608), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8940000534057617), UNDEF(0x0), FLOAT(1.2079997062683105), UNDEF(0x0), FLOAT(-3.0799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(-135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2979998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<k>Freakin' woman... All these months later, and the", UNDEF(0x0), INT(10), UNDEF(0x0), 'wound STILL hurts...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "You sure I'm clear to join the Ultra Match tomorrow?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "<k>Dunno. Injury's looking good, though.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<k>That's all you gotta say?! The hell am I payin' you", UNDEF(0x0), INT(10), UNDEF(0x0), 'for, Doc?!', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(32608), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Got stabbed some time ago down here in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Blacklight District.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Doc's sayin' it's all healed, but man...there's days", UNDEF(0x0), INT(10), UNDEF(0x0), 'where it aches like no tomorrow...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I'm the champ of the arena, though—I can't afford to", UNDEF(0x0), INT(10), UNDEF(0x0), "look like a wimp out there. If I'm joining the Ultra", UNDEF(0x0), INT(10), UNDEF(0x0), 'Match, I gotta be in tip-top shape.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_JOE

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_84", LoadResult(0))
    JUMP('Loc_85')

    Label("Loc_84")

    CallFunction("flag", [INT(32209)])
    JumpWhenFalse("Loc_86", LoadResult(0))
    JUMP('Loc_85')

    Label("Loc_86")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_87", LoadResult(0))
    JUMP('Loc_85')

    Label("Loc_87")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_85", LoadResult(0))
    CallFunction("flag", [INT(32608)])
    JumpWhenFalse("Loc_88", isfalse(LoadResult(0)))
    CallFunction("talk_entry", [INT(11130), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("talk_entry", [INT(11133), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])
    CallFunction("camera_lookat", [FLOAT(2.8940000534057617), FLOAT(1.2079997062683105), FLOAT(-3.0799999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.0), FLOAT(-135.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2979998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(29.0), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11130), '<#E[9]#M_2#B_0>', '<k>Maldita mulher... Meses depois, e a', INT(10), 'ferida AINDA dói...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11130), '<#E_8#M_2#B_0>', 'Tem certeza que tô liberado pra Ultra Luta amanhã?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_A#B_0>', '<k>Sei lá. Mas o machucado parece estar bom.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11130), '<#E_2#M_2#B_0>', '<k>É só isso que tem a dizer?! Diabos, tô te pagando', INT(10), 'pra quê, Doutora?!'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(32608)])
    JUMP('Loc_85')

    Label("Loc_88")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11130), '<#E_0#M_0#B_0>', 'Fui esfaqueado um tempo atrás aqui no', INT(10), 'Distrito Blacklight.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11130), '<#E_0#M_0#B_0>', 'A Doutora diz que tá curado, mas cara... tem dias', INT(10), 'que dói pra caramba...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11130), '<#E_0#M_0#B_0>', 'Mas eu sou o campeão da arena—não posso me dar ao luxo', INT(10), 'de parecer um fracote lá fora. Se vou entrar na Ultra', INT(10), 'Luta, tenho que estar em plena forma.'])
    CallFunction("wait_prompt", [])

    Label("Loc_85")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9e4d
    set_current_function("TK_ISABELL")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Y'know, the kingpin and I actually like to share a few", UNDEF(0x0), INT(10), UNDEF(0x0), 'drinks on occasion.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Boy, can they put 'em down.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<k>You trying to give us a hint or something?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "Just making small talk, is all. But they're a smoker,", UNDEF(0x0), INT(10), UNDEF(0x0), "too, if you're curious.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<k>(She's almost certainly taunting us. But maybe...)", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B[7]>', UNDEF(0x0), 'Speaking of my younger years, the Calvard Medical', UNDEF(0x0), INT(10), UNDEF(0x0), "Association's having a conference today.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B[0]>', UNDEF(0x0), "An old friend of mine's supposed to be attending.", UNDEF(0x0), INT(10), UNDEF(0x0), "Whether we'll have a chance to catch up after,", UNDEF(0x0), INT(10), UNDEF(0x0), 'though, is a different story.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_A#B[0]>', UNDEF(0x0), 'Must be tough working at such a big hospital. Maybe', UNDEF(0x0), INT(10), UNDEF(0x0), "I'll drop on by just to bug 'em.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_ISABELL

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_89", LoadResult(0))
    JUMP('Loc_90')

    Label("Loc_89")

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_91", LoadResult(0))
    JUMP('Loc_90')

    Label("Loc_91")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_92", LoadResult(0))
    JUMP('Loc_90')

    Label("Loc_92")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_90", LoadResult(0))
    CallFunction("flag", [INT(150)])
    JumpWhenFalse("Loc_93", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B_0>', 'Sabe, o chefão e eu na verdade gostamos de tomar uns', INT(10), 'drinques de vez em quando.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B_0>', 'Rapaz, e como eles bebem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<k>Tá tentando dar uma dica pra gente ou algo assim?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_A#B_0>', 'Só jogando conversa fora, só isso. Mas também é fumante,', INT(10), 'se estiverem curiosos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', '<k>(Ela com certeza tá provocando a gente. Mas talvez...)'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(150)])
    JUMP('Loc_90')

    Label("Loc_93")

    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B[7]>', 'Falando da minha juventude, a Associação Médica de', INT(10), 'Calvard tá dando uma conferência hoje.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B[0]>', 'Um velho amigo meu deve participar.', INT(10), 'Agora, se vamos ter chance de botar o papo em dia depois,', INT(10), 'aí já é outra história.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_A#B[0]>', 'Deve ser duro trabalhar num hospital tão grande. Talvez', INT(10), 'eu dê um pulo lá só pra encher o saco.'])
    CallFunction("wait_prompt", [])

    Label("Loc_90")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa0dd
    set_current_function("SB_01_10_00")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2532), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.120999336242676), UNDEF(0x0), FLOAT(1.0829997062683105), UNDEF(0x0), FLOAT(-3.1059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.347999572753906), UNDEF(0x0), FLOAT(-150.87396240234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.871999979019165), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(9012), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(9015), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(3.3259992599487305), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.2309999465942383), UNDEF(0x0), FLOAT(183.69696044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.130000114440918), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.4749999046325684), UNDEF(0x0), FLOAT(147.43597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(2.856999397277832), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.806999921798706), UNDEF(0x0), FLOAT(179.83099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.185999870300293), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.7699999809265137), UNDEF(0x0), FLOAT(143.48199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.6919994354248047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.1579999923706055), UNDEF(0x0), FLOAT(173.25), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.3389997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.3329997062683105), UNDEF(0x0), FLOAT(127.99600219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(3.7659997940063477), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.9769999980926514), UNDEF(0x0), FLOAT(194.96197509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(2.182999610900879), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.0369997024536133), UNDEF(0x0), FLOAT(163.3399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(3.125), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(-3.1999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0), FLOAT(3.1389999389648438), UNDEF(0x0), FLOAT(0.007999997586011887), UNDEF(0x0), FLOAT(6.504999160766602), UNDEF(0x0), FLOAT(173.35595703125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniCampWait2Loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSitLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11210), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41480), UNDEF(0x0), 'Seems I could make some good cash from this, but', UNDEF(0x0), INT(10), UNDEF(0x0), "without knowing exactly what's going on, ehh...", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>'Sup, Isabelle. Somethin' on your mind?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSitEnd', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41481), UNDEF(0x0), 'Ah, Arkride. A little birdie by the name of Bermotti', UNDEF(0x0), INT(10), UNDEF(0x0), "mentioned you'd be coming.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[11111111111111111111111111110]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41482), UNDEF(0x0), 'Sounds like you and the deliverywoman—or', UNDEF(0x0), INT(10), UNDEF(0x0), 'astronaut, rather—finally met face-to-face?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.991999626159668), UNDEF(0x0), FLOAT(1.0429997444152832), UNDEF(0x0), FLOAT(-1.679999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.81199836730957), UNDEF(0x0), FLOAT(-11.841999053955078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7019996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<K>Word travels fast. Maybe a little TOO fast, in', UNDEF(0x0), INT(10), UNDEF(0x0), 'this case.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<KR>What can I say? Bermotti's an old classmate from my", UNDEF(0x0), INT(10), UNDEF(0x0), 'med school days. We keep in close touch.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>(Ah. If I'm not mistaken, Mr. Bermotti also", UNDEF(0x0), INT(10), UNDEF(0x0), 'graduated from Remiferia Medical College, yes?)', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>(That's right. Although, he pursued a degree in", UNDEF(0x0), INT(10), UNDEF(0x0), 'pharmaceuticals rather than following the pre-med', UNDEF(0x0), INT(10), UNDEF(0x0), 'track.)', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(40), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>That son of a gun. Must've figured we'd find our way", UNDEF(0x0), INT(10), UNDEF(0x0), 'over here eventually.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Well, anyway, I take it we're not the only ones", UNDEF(0x0), INT(10), UNDEF(0x0), "thinkin' something's off with the Blacklight District.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "<KR>You'd be right. Though I should preface that my", UNDEF(0x0), INT(10), UNDEF(0x0), "perspective's limited to what's in my purview.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>Over the past few days, there's been an uptick in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'number of arena contestants showing up late', UNDEF(0x0), INT(10), UNDEF(0x0), 'for fights.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_A#M_A#B_0>', UNDEF(0x0), '<KR>Their excuses for all these unpunctual arrivals are', UNDEF(0x0), INT(10), UNDEF(0x0), "never clear, and it's been causing a lot of, shall we say,", UNDEF(0x0), INT(10), UNDEF(0x0), "'disputes.'", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyoteSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), "<KR>Though you won't hear me complaining about it,", UNDEF(0x0), INT(10), UNDEF(0x0), 'mind. Street brawls and scores of injuries are how I', UNDEF(0x0), INT(10), UNDEF(0x0), 'rake in the dough.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[9]#M_4#B_0>', UNDEF(0x0), '<KR>That being said, the fact that this is getting to be a', UNDEF(0x0), INT(10), UNDEF(0x0), 'trend is worthy of concern.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<KR>I've tried probing the causes for their tardiness out of", UNDEF(0x0), INT(10), UNDEF(0x0), 'them during treatment, but their answers always', UNDEF(0x0), INT(10), UNDEF(0x0), 'wander off the mark.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<KR>If that has been a frequent occurrence, then there is', UNDEF(0x0), INT(10), UNDEF(0x0), 'sure to be a reason behind it all.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>Has anyone been investigating the matter apart from', UNDEF(0x0), INT(10), UNDEF(0x0), 'yourself, madam?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>The arena management, yeah, but they haven't turned", UNDEF(0x0), INT(10), UNDEF(0x0), 'up anything yet.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(15), UNDEF(0x0), INT(60), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), '<KR>Other than them... Hmm...', UNDEF(0x0), INT(10), UNDEF(0x0), 'I can think of one obvious likelihood.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3332]#M_2#B_0>', UNDEF(0x0), '<K>The kingpin, you mean?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(33661), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>There's that name again...", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>The what now?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(60), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<K>The Blacklight District's head honcho and liaison to", UNDEF(0x0), INT(10), UNDEF(0x0), 'the outside world—a person everybody here is', UNDEF(0x0), INT(10), UNDEF(0x0), 'indebted to.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<K>Folks call 'em the 'kingpin,' but as for who they", UNDEF(0x0), INT(10), UNDEF(0x0), "actually are or what they're like, I couldn't tell you.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<KR>Even within the guild, all I've heard is word", UNDEF(0x0), INT(10), UNDEF(0x0), 'of mouth.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<KR>It's said that they played a pivotal role in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'development of what would eventually grow into the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Blacklight District.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), "<KR>So, you're familiar with them, eh, Arkride? Heh.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Why am I not surprised?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), "<KR>I also wouldn't be shocked if they were looking into", UNDEF(0x0), INT(10), UNDEF(0x0), 'this as we speak.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>Just to clarify, I've never actually met the kingpin", UNDEF(0x0), INT(10), UNDEF(0x0), 'in person.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>But I wouldn't mind havin' a chat with 'em, if only to", UNDEF(0x0), INT(10), UNDEF(0x0), "do a lil' info swap. Mind hookin' us up?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[9]#M_4#B_0>', UNDEF(0x0), '<KR>Oh, come on, now... You know better than that.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), "<KR>I can't just tell you who the kingpin is or where to", UNDEF(0x0), INT(10), UNDEF(0x0), 'find them all willy-nilly.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_A#M_4#B_0>', UNDEF(0x0), "<KR>Not without breaking the Blacklight District's code", UNDEF(0x0), INT(10), UNDEF(0x0), 'of honor, anyway.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<K>Damn it. Figured it wouldn't be that easy.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<K>Oh, well. You gave us some good stuff to chew on, so', UNDEF(0x0), INT(10), UNDEF(0x0), 'thanks for the help.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), '<KR>Think nothing of it.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "<KR>I'll more than likely be needing your help in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'future, so you can consider this a small act of charity.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[3]#M_4#B_0>', UNDEF(0x0), "<KR>Of course, cough up enough mira, and I'd be perfectly", UNDEF(0x0), INT(10), UNDEF(0x0), 'happy to loosen my lips a little more.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = ['c04dor00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0), FLOAT(3.618999481201172), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.3799996376037598), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(-60), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0), 'Joe Browning', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11130), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>Hey, Doc. So about that injury from the other day...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11130), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), "<K>Well, we'll let you get back to work. See you later.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_01_10_00

    CallFunction("EVENT_BEGIN", [INT(2532)])
    CallFunction("camera_lookat", [FLOAT(3.120999336242676), FLOAT(1.0829997062683105), FLOAT(-3.1059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.347999572753906), FLOAT(-150.87396240234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.871999979019165), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(4))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(3))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("flag", [INT(9012)])
    JumpWhenFalse("Loc_94", LoadResult(0))
    AssignVar("VAR_5", INT(4))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(3))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    JUMP('Loc_95')

    Label("Loc_94")

    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_96", LoadResult(0))
    AssignVar("VAR_5", INT(2))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(4))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    JUMP('Loc_95')

    Label("Loc_96")

    CallFunction("flag", [INT(9015)])
    JumpWhenFalse("Loc_95", LoadResult(0))
    AssignVar("VAR_5", INT(2))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", INT(3))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")

    Label("Loc_95")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(11133), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(11130), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11133), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11130), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(3.3259992599487305), FLOAT(-0.0), FLOAT(-1.2309999465942383), FLOAT(183.69696044921875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(2.130000114440918), FLOAT(-0.0), FLOAT(-1.4749999046325684), FLOAT(147.43597412109375)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(2.856999397277832), FLOAT(-0.0), FLOAT(-0.806999921798706), FLOAT(179.83099365234375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(1.185999870300293), FLOAT(-0.0), FLOAT(-0.7699999809265137), FLOAT(143.48199462890625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.6919994354248047), FLOAT(-0.0), FLOAT(-1.1579999923706055), FLOAT(173.25)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(1.3389997482299805), FLOAT(-0.0), FLOAT(-1.3329997062683105), FLOAT(127.99600219726562)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(3.7659997940063477), FLOAT(-0.0), FLOAT(-0.9769999980926514), FLOAT(194.96197509765625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(2.182999610900879), FLOAT(-0.0), FLOAT(-1.0369997024536133), FLOAT(163.3399658203125)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(3.125), FLOAT(0.0029999995604157448), FLOAT(-3.1999998092651367), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(11130), FLOAT(3.1389999389648438), FLOAT(0.007999997586011887), FLOAT(6.504999160766602), FLOAT(173.35595703125)])
    Command("SetAnimation", [INT(6), INT(2), 'AniCampWait2Loop', FLOAT(0.0)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniSitWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSianSitLoop', FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11210)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_2#B_0>', INT(11), INT(41480), 'Parece que daria pra tirar uma boa grana disso, mas', INT(10), 'sem saber exatamente o que tá rolando, ehh...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(11133), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>E aí, Isabelle. Alguma coisa te incomodando?'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(11133), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(11133), '#E_E#M_2#B_0'])
    CallFunction("CHR_LOOK_RESET", [INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11133), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSianSitEnd', FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B_0>', INT(11), INT(41481), 'Ah, Arkride. Um passarinho chamado Bermotti', INT(10), 'mencionou que você viria.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E[11111111111111111111111111110]#M_4#B_0>', INT(11), INT(41482), 'Parece que você e a entregadora—ou melhor,', INT(10), 'astronauta—finalmente se encontraram cara a cara?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(2.991999626159668), FLOAT(1.0429997444152832), FLOAT(-1.679999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.81199836730957), FLOAT(-11.841999053955078), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7019996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_HIYAASE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>As notícias voam. Talvez rápido DEMAIS,', INT(10), 'nesse caso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_4#B_0>', '<KR>O que posso dizer? O Bermotti é um velho colega da', INT(10), 'época da faculdade de medicina. Mantemos contato.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', '<KR>(Ah. Se não me engano, o Sr. Bermotti também', INT(10), 'se formou na Faculdade de Medicina de Remiferia, não?)'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(11), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_A#B_0>', '<KR>(Isso mesmo. Embora ele tenha buscado um diploma em', INT(10), 'farmácia em vez de seguir o caminho', INT(10), 'de medicina.)'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(0), INT(-5), INT(40), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>Aquele filho da mãe. Deve ter imaginado que a gente', INT(10), 'acabaria vindo pra cá uma hora ou outra.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(0), INT(11133), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Bom, de qualquer forma, imagino que não somos os únicos', INT(10), 'achando que tem algo errado no Distrito Blacklight.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_A#B_0>', '<KR>Acertou. Embora eu deva avisar que minha', INT(10), 'perspectiva se limita ao que está na minha alçada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_0#B_0>', '<KR>Nos últimos dias, houve um aumento no', INT(10), 'número de competidores da arena chegando atrasados', INT(10), 'para as lutas.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_A#M_A#B_0>', '<KR>As desculpas deles para esses atrasos', INT(10), 'nunca são claras, e isso tem causado muitas, digamos,', INT(10), "'disputas'."])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvTeburiRyoteSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[5]#M_4#B_0>', '<KR>Mas não vai me ouvir reclamando disso, hein.', INT(10), 'Brigadas de rua e um monte de ferimentos é como eu', INT(10), 'encho o bolso de grana.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(6), FLOAT(0.5999999046325684)])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_HIYAASE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSianFSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[9]#M_4#B_0>', '<KR>Dito isso, o fato de que isso está virando uma', INT(10), 'tendência é motivo de preocupação.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_8#M_0#B_0>', '<KR>Tentei sondar as causas dos atrasos com eles', INT(10), 'durante o tratamento, mas as respostas sempre', INT(10), 'fogem do assunto.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', '<KR>Se isso tem sido uma ocorrência frequente, então', INT(10), 'com certeza há uma razão por trás de tudo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5), INT(11133), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', '<KR>Alguém tem investigado o assunto além da', INT(10), 'senhora, madame?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11133), INT(5), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSianFSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_0#B_0>', '<KR>A administração da arena, sim, mas não', INT(10), 'descobriram nada ainda.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(11133), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(11133), INT(15), INT(60), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvTemuneSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_0#B[7]>', '<KR>Além deles... Hmm...', INT(10), 'Consigo pensar numa possibilidade óbvia.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[3332]#M_2#B_0>', '<K>O chefão, você quer dizer?'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_PA", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_PA", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("flag", [INT(33661)])
    JumpWhenFalse("Loc_97", LoadResult(0))
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_2#B_0>', '<KR>Lá vem esse nome de novo...'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_98')

    Label("Loc_97")

    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(10), '<#E_0#M_2#B_0>', '<KR>O quem agora?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(0), INT(-5), INT(60), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<K>O manda-chuva do Distrito Blacklight e contato com', INT(10), 'o mundo exterior—uma pessoa a quem todos aqui', INT(10), 'devem favores.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(0), INT(11133), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', "<K>O pessoal chama de 'chefão', mas sobre quem", INT(10), 'realmente é ou como é, não saberia dizer.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(11), '<#E[1]#M_0#B_0>', '<KR>Mesmo dentro da guilda, tudo que ouvi foram', INT(10), 'boatos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_0#B_0>', '<KR>Dizem que teve um papel fundamental no', INT(10), 'desenvolvimento do que acabaria se tornando o', INT(10), 'Distrito Blacklight.'])
    CallFunction("wait_prompt", [])

    Label("Loc_98")

    CallFunction("CHR_HEAD_YES", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(11133), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(11133), INT(0), FLOAT(0.8999998569488525)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvTemuneSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_4#B_0>', '<KR>Então, você conhece a peça, hein, Arkride? Heh.', INT(10), 'Por que não estou surpresa?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E[1]#M_4#B_0>', '<KR>Também não ficaria chocada se estivesse investigando', INT(10), 'isso neste exato momento.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>Só pra esclarecer, nunca encontrei o chefão', INT(10), 'pessoalmente.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Mas não me importaria de bater um papo, nem que fosse', INT(10), 'pra trocar umas informações. Importa de fazer a ponte?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvTeburiSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[9]#M_4#B_0>', '<KR>Ah, qual é... Você sabe que não é assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[7]#M_2#B_0>', '<KR>Não posso simplesmente te dizer quem é o chefão', INT(10), 'ou onde encontrá-lo assim do nada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_A#M_4#B_0>', '<KR>Não sem quebrar o código de honra do', INT(10), 'Distrito Blacklight, pelo menos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<K>Droga. Imaginei que não seria tão fácil.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', '<K>Bom, fazer o quê. Você nos deu algo pra pensar, então', INT(10), 'valeu pela ajuda.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E[5]#M_4#B_0>', '<KR>Não foi nada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11133), '<#E_2#M_4#B_0>', '<KR>É bem provável que eu precise da sua ajuda no', INT(10), 'futuro, então considere isso um pequeno ato de caridade.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[3]#M_4#B_0>', '<KR>Claro, desembolse miras o suficiente, e eu ficaria', INT(10), 'perfeitamente feliz em soltar a língua um pouco mais.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(40066), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("OBJ_DOOR_ANI", ['c04dor00', 'wait1', FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(11130), FLOAT(3.618999481201172), FLOAT(-0.0), FLOAT(1.3799996376037598), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(11130), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(0), INT(5), INT(-60), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(11130), 'Joe Browning'])
    Command("Cmd_text_06", [INT(11130), '<#E_8#M_2#B_0>', '<K>Ei, Doutora. Sobre aquele machucado do outro dia...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(11130), ''])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B[7]>', '<K>Bem, vamos deixar você voltar ao trabalho. Até mais.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0xbda9
    set_current_function("SB_01_10_00_END")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(1.1549997329711914), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.34499990940093994), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(33661), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_01_10_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(1.1549997329711914), FLOAT(-0.0), FLOAT(0.34499990940093994), FLOAT(0.0)])
    CallFunction("flag", [INT(33661)])
    JumpWhenFalse("Loc_99", LoadResult(0))
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    JUMP('Loc_100')

    Label("Loc_99")

    CallFunction("EVENT_END", [])

    Label("Loc_100")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe2a
    set_current_function("SB_02C_05_01")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2657), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.126999855041504), UNDEF(0x0), FLOAT(1.0169997215270996), UNDEF(0x0), FLOAT(-0.9539999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.618999481201172), UNDEF(0x0), FLOAT(-137.43597412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.620998382568359), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0665', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0501', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.940999984741211), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.8779993057250977), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(2.4439992904663086), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.413999557495117), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(3.5799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.3069992065429688), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(2.7089996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.4739999771118164), UNDEF(0x0), FLOAT(182.37298583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(4.37299919128418), UNDEF(0x0), FLOAT(0.007999997586011887), UNDEF(0x0), FLOAT(3.48799991607666), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(2.739999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.138999938964844), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(3.050999641418457), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.905999183654785), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(1.0959997177124023), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.173999786376953), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0), FLOAT(0.28999996185302734), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.096999168395996), UNDEF(0x0), FLOAT(213.52294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(1.2699999809265137), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.733999252319336), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(3.719999313354492), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.48799991607666), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniCampWait2Loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(11122), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.4039993286132812), UNDEF(0x0), FLOAT(58.88999938964844), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-4.269998550415039), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.5889997482299805), UNDEF(0x0), FLOAT(1.99399995803833), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitSankaku', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobDead2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E[D]#M_6#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_8#M_8#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(15007), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(15008), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.29399991035461426), UNDEF(0x0), FLOAT(1.0279998779296875), UNDEF(0x0), FLOAT(-2.1349992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.157997131347656), UNDEF(0x0), FLOAT(-156.781005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.406000137329102), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.163999557495117), UNDEF(0x0), FLOAT(1.0279998779296875), UNDEF(0x0), FLOAT(2.3429994583129883), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.472000122070312), UNDEF(0x0), FLOAT(-111.76199340820312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11210), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04599998891353607), UNDEF(0x0), FLOAT(0.49699997901916504), UNDEF(0x0), FLOAT(-2.3889999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.550994873046875), UNDEF(0x0), FLOAT(-160.21295166015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4210000038146973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.08499997854232788), UNDEF(0x0), FLOAT(0.49699997901916504), UNDEF(0x0), FLOAT(-2.4579992294311523), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.468994140625), UNDEF(0x0), FLOAT(-144.12396240234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Injured person', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[D]#M_6#B_0>', UNDEF(0x0), 'Agh... *cough* *wheeze*', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.0989990234375), UNDEF(0x0), FLOAT(0.2489999532699585), UNDEF(0x0), FLOAT(-2.5299997329711914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.48699951171875), UNDEF(0x0), FLOAT(-128.7979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.096999168395996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.990999221801758), UNDEF(0x0), FLOAT(0.2489999532699585), UNDEF(0x0), FLOAT(-2.5169992446899414), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.321998596191406), UNDEF(0x0), FLOAT(-131.16497802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.678999900817871), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(10), UNDEF(0x0), INT(40), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Injured person', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_8#M_8#B_0>', UNDEF(0x0), 'Aaah... My...arm...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.25), UNDEF(0x0), FLOAT(1.1429996490478516), UNDEF(0x0), FLOAT(2.344999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.455999374389648), UNDEF(0x0), FLOAT(28.31800079345703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'This is awful...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(5), UNDEF(0x0), INT(40), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "With such a big uprising, it's not unexpected. Still...", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.682999610900879), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(2.6949996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.055999755859375), UNDEF(0x0), FLOAT(-13.481998443603516), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6319999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'No fatalities so far. That counts for something.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "What's this calming aroma I smell?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(11122), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Looks like they're being treated with herbal remedies.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(11122), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'It looks like some kind of first aid, just with herbs?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(11122), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'I see. They have been treated with herbs from the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Central East.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7189998626708984), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(2.346999168395996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.68899917602539), UNDEF(0x0), FLOAT(-143.3299560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6319999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0), FLOAT(67.00299072265625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Yes. I've been doing everything I can, offering pain", UNDEF(0x0), INT(10), UNDEF(0x0), 'relief and sanitation, and staunching any bleeding,', UNDEF(0x0), INT(10), UNDEF(0x0), 'with good old traditional medicine.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11122), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Though I'm not sure whether or not I can depend on", UNDEF(0x0), INT(10), UNDEF(0x0), 'you to handle the surgeries.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8689999580383301), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(2.37399959564209), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.256999969482422), UNDEF(0x0), FLOAT(38.05499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4930000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), 'Heh heh. I can handle it. I might be a back-alley', UNDEF(0x0), INT(10), UNDEF(0x0), "doctor, but I'm still a doctor.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0850000381469727), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.05499999225139618), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.7319998741149902), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.2329999804496765), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(2.6999998092651367), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.5479998588562012), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.8220000267028809), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.7200000286102295), UNDEF(0x0), FLOAT(202.39996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.732999801635742), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(3.3779993057250977), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.7289998531341553), UNDEF(0x0), FLOAT(205.6099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(1.0119996070861816), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.9159998893737793), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.368000030517578), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.11899998784065247), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(0.10699999332427979), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.812999963760376), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0), FLOAT(-0.0989999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.8289999961853027), UNDEF(0x0), FLOAT(133.697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.6329998970031738), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.2859997749328613), UNDEF(0x0), FLOAT(191.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Back-Alley Doctor Isabelle provided astoundingly', UNDEF(0x0), INT(10), UNDEF(0x0), 'efficient care to the injured.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(41302), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7239999771118164), UNDEF(0x0), FLOAT(0.7019999027252197), UNDEF(0x0), FLOAT(-2.5260000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.734996795654297), UNDEF(0x0), FLOAT(-29.65599822998047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4489998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6659998893737793), UNDEF(0x0), FLOAT(1.2819995880126953), UNDEF(0x0), FLOAT(-2.3259992599487305), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.923999786376953), UNDEF(0x0), FLOAT(-23.18000030517578), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = ['#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'You really are impressive, Isabelle. Mind teaching me', UNDEF(0x0), INT(10), UNDEF(0x0), 'some of that next time?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7630000114440918), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.8329999446868896), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.777000427246094), UNDEF(0x0), FLOAT(36.74598693847656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5029993057250977), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Seems everyone's chi is flowing smoothly. That's the", UNDEF(0x0), INT(10), UNDEF(0x0), 'power of herbs, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5850), UNDEF(0x0), '<#E[8888888881]#M_0#B_0>', UNDEF(0x0), "You don't seem to have a license, doctor... But I'll", UNDEF(0x0), INT(10), UNDEF(0x0), "pretend I didn't see anything.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5850), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Including the fact that you're operating in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Blacklight District.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.620999813079834), UNDEF(0x0), FLOAT(1.364999771118164), UNDEF(0x0), FLOAT(-0.7359998226165771), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.376998901367188), UNDEF(0x0), FLOAT(178.7459716796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9389991760253906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(5850), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(354.137939453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), 'Thanks for being so accommodating. Gotta say, this', UNDEF(0x0), INT(10), UNDEF(0x0), "is pretty handy, isn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvEnzetu', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "It's a great way to make some guilt-free money off the", UNDEF(0x0), INT(10), UNDEF(0x0), 'survivors.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4119997024536133), UNDEF(0x0), FLOAT(1.2699999809265137), UNDEF(0x0), FLOAT(-0.17899996042251587), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.830999374389648), UNDEF(0x0), FLOAT(26.113998413085938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'A-Ahaha...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[999999999,[autoE8]]#M_A#B_0>', UNDEF(0x0), "I'm not sure I can agree with your way of doing", UNDEF(0x0), INT(10), UNDEF(0x0), "things, but I won't deny it helps having someone", UNDEF(0x0), INT(10), UNDEF(0x0), 'dependable in these situations...', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19499999284744263), UNDEF(0x0), FLOAT(1.2699999809265137), UNDEF(0x0), FLOAT(-1.434000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.676998138427734), UNDEF(0x0), FLOAT(-133.0780029296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2880001068115234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(11122), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvEnzetuEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Can I count on you to handle the clinic, Maja?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11122), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I...suppose that's fine. Are you helping out the", UNDEF(0x0), INT(10), UNDEF(0x0), 'spriggan and his assistants?', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4609999656677246), UNDEF(0x0), FLOAT(1.4029998779296875), UNDEF(0x0), FLOAT(-0.8689999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6449995040893555), UNDEF(0x0), FLOAT(30.582000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yep. Figured I'd cash in on all the fun they attract,", UNDEF(0x0), INT(10), UNDEF(0x0), "y'know?", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "'Fun,' she says... Well, whatever. We need all the help", UNDEF(0x0), INT(10), UNDEF(0x0), 'we can get here.', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0399999618530273), UNDEF(0x0), FLOAT(1.4270000457763672), UNDEF(0x0), FLOAT(0.5309998989105225), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.00899887084961), UNDEF(0x0), FLOAT(23.949996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0739994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniCampWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'There are surely others in need of assistance, so', UNDEF(0x0), INT(10), UNDEF(0x0), "let's hurry.", UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02C_05_01

    CallFunction("EVENT_BEGIN", [INT(2657)])
    CallFunction("camera_lookat", [FLOAT(-1.126999855041504), FLOAT(1.0169997215270996), FLOAT(-0.9539999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.618999481201172), FLOAT(-137.43597412109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.620998382568359), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(65535))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_1P", [INT(3), LoadInt(-16)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_1P", [INT(10), LoadInt(-20)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_1P", [INT(5), LoadInt(-24)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(5850), '', '', INT(0)])
    CallFunction("chr_create", [INT(11133), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0665', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0501', '', INT(0)])
    CallFunction("chr_create", [INT(11122), '', '', INT(0)])
    JumpWhenFalse("Loc_101", LoadVar("VAR_1"))
    CallFunction("chr_create", [INT(3), '', '', INT(0)])

    Label("Loc_101")

    JumpWhenFalse("Loc_102", LoadVar("VAR_2"))
    CallFunction("chr_create", [INT(10), '', '', INT(0)])

    Label("Loc_102")

    JumpWhenFalse("Loc_103", LoadVar("VAR_3"))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_103")

    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5850), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11133), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11122), INT(0), INT(0)])
    JumpWhenFalse("Loc_104", LoadVar("VAR_1"))
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])

    Label("Loc_104")

    JumpWhenFalse("Loc_105", LoadVar("VAR_2"))
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])

    Label("Loc_105")

    JumpWhenFalse("Loc_106", LoadVar("VAR_3"))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_106")

    CallFunction("chr_set_pos", [INT(0), FLOAT(1.940999984741211), FLOAT(-0.0), FLOAT(2.8779993057250977), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(2.4439992904663086), FLOAT(-0.0), FLOAT(2.413999557495117), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(3.5799999237060547), FLOAT(-0.0), FLOAT(2.3069992065429688), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(2.7089996337890625), FLOAT(-0.0), FLOAT(3.4739999771118164), FLOAT(182.37298583984375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(4.37299919128418), FLOAT(0.007999997586011887), FLOAT(3.48799991607666), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(2.739999771118164), FLOAT(-0.0), FLOAT(4.138999938964844), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(3.050999641418457), FLOAT(-0.0), FLOAT(2.905999183654785), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(5850), FLOAT(1.0959997177124023), FLOAT(-0.0), FLOAT(4.173999786376953), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(11122), FLOAT(0.28999996185302734), FLOAT(-0.0), FLOAT(2.096999168395996), FLOAT(213.52294921875)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(1.2699999809265137), FLOAT(-0.0), FLOAT(2.733999252319336), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(3.719999313354492), FLOAT(-0.0), FLOAT(3.48799991607666), FLOAT(191.0009765625)])
    Command("SetAnimation", [INT(6), INT(2), 'AniCampWait2Loop', FLOAT(0.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(11133), INT(11122), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvUdegumiFLoop', INT(-1), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-0.0009999996982514858), FLOAT(-0.0), FLOAT(-2.4039993286132812), FLOAT(58.88999938964844)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-4.269998550415039), FLOAT(-0.0), FLOAT(-2.5889997482299805), FLOAT(1.99399995803833)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniMobSitSankaku', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniMobDead2', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(40301), '#E[D]#M_6#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_8#M_8#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(5850), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("CHR_DISABLE", [INT(15007)])
    CallFunction("CHR_DISABLE", [INT(15008)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(0.29399991035461426), FLOAT(1.0279998779296875), FLOAT(-2.1349992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.157997131347656), FLOAT(-156.781005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.406000137329102), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.163999557495117), FLOAT(1.0279998779296875), FLOAT(2.3429994583129883), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.472000122070312), FLOAT(-111.76199340820312), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11210)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunction("camera_lookat", [FLOAT(0.04599998891353607), FLOAT(0.49699997901916504), FLOAT(-2.3889999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.550994873046875), FLOAT(-160.21295166015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4210000038146973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.08499997854232788), FLOAT(0.49699997901916504), FLOAT(-2.4579992294311523), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.468994140625), FLOAT(-144.12396240234375), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_YES", [INT(40301), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_display_name", [INT(40301), 'Pessoa ferida'])
    Command("Cmd_text_06", [INT(40301), '<#E[D]#M_6#B_0>', 'Argh... *tosse* *chiado*'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40301), ''])
    CallFunction("camera_lookat", [FLOAT(-4.0989990234375), FLOAT(0.2489999532699585), FLOAT(-2.5299997329711914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.48699951171875), FLOAT(-128.7979736328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.096999168395996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.990999221801758), FLOAT(0.2489999532699585), FLOAT(-2.5169992446899414), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(31.321998596191406), FLOAT(-131.16497802734375), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.678999900817871), INT(4), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(40302), INT(10), INT(40), FLOAT(0.5999999046325684)])
    CallFunction("chr_set_display_name", [INT(40302), 'Pessoa ferida'])
    Command("Cmd_text_06", [INT(40302), '<#E_8#M_8#B_0>', 'Aaah... Meu... braço...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40302), ''])
    CallFunction("camera_lookat", [FLOAT(2.25), FLOAT(1.1429996490478516), FLOAT(2.344999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.455999374389648), FLOAT(28.31800079345703), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4499998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Isso é horrível...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(11), INT(5), INT(40), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTemune', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_2#B_0>', 'Com um tumulto tão grande, não é inesperado. Ainda assim...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(3.682999610900879), FLOAT(1.3329997062683105), FLOAT(2.6949996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.055999755859375), FLOAT(-13.481998443603516), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6319999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8), '<#E_0#M_0#B_0>', 'Nenhuma fatalidade até agora. Isso vale de alguma coisa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(2), INT(5), INT(-20), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(2), '<#E_0#M_0#B_0>', 'Que aroma calmante é esse que estou sentindo?'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_107", LoadVar("VAR_1"))
    CallFunction("chr_look_chr", [INT(3), INT(11122), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', 'Parece que estão sendo tratados com remédios de ervas.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvUdegumiEnd', INT(-1), FLOAT(1.0)])
    JUMP('Loc_108')

    Label("Loc_107")

    JumpWhenFalse("Loc_109", LoadVar("VAR_2"))
    CallFunction("chr_look_chr", [INT(10), INT(11122), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvSian', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_0#B_0>', 'Parecem primeiros socorros, só que com ervas?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvSianEnd', INT(-1), FLOAT(1.0)])
    JUMP('Loc_108')

    Label("Loc_109")

    JumpWhenFalse("Loc_108", LoadVar("VAR_3"))
    CallFunction("CHR_HEAD_YES", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(5), INT(11122), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', 'Entendo. Eles foram tratados com ervas do', INT(10), 'Oriente Central.'])
    CallFunction("wait_prompt", [])

    Label("Loc_108")

    CallFunction("camera_lookat", [FLOAT(0.7189998626708984), FLOAT(1.3329997062683105), FLOAT(2.346999168395996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.68899917602539), FLOAT(-143.3299560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6319999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_turn_to", [INT(11122), FLOAT(67.00299072265625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(11122), INT(2), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11122), '<#E[1]#M_0#B_0>', 'Sim. Tenho feito tudo o que posso, oferecendo alívio', INT(10), 'pra dor e higienização, e estancando sangramentos,', INT(10), 'com a boa e velha medicina tradicional.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_turn", [INT(11122)])
    CallFunction("chr_look_chr", [INT(11122), INT(11133), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11122), INT(2), 'AniEvTeburi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Embora eu não tenha certeza se posso depender de', INT(10), 'você pra lidar com as cirurgias.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.8689999580383301), FLOAT(1.3329997062683105), FLOAT(2.37399959564209), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.256999969482422), FLOAT(38.05499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4930000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_YES", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_LOOK_RESET", [INT(11133), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvUdegumiFEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_4#B_0>', 'Heh heh. Eu dou conta. Posso ser uma médica de', INT(10), 'beco, mas ainda sou uma médica.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(1.0850000381469727), FLOAT(-0.0), FLOAT(0.05499999225139618), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(1.7319998741149902), FLOAT(-0.0), FLOAT(-0.2329999804496765), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(2.6999998092651367), FLOAT(-0.0), FLOAT(-0.5479998588562012), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(1.8220000267028809), FLOAT(-0.0), FLOAT(0.7200000286102295), FLOAT(202.39996337890625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(2.732999801635742), FLOAT(-0.0), FLOAT(0.6970000267028809), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(3.3779993057250977), FLOAT(-0.0), FLOAT(0.7289998531341553), FLOAT(205.6099853515625)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(1.0119996070861816), FLOAT(-0.0), FLOAT(0.9159998893737793), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.368000030517578), FLOAT(-0.0), FLOAT(-0.11899998784065247), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(5850), FLOAT(0.10699999332427979), FLOAT(-0.0), FLOAT(0.812999963760376), FLOAT(191.0009765625)])
    CallFunction("chr_set_pos", [INT(11122), FLOAT(-0.0989999771118164), FLOAT(0.0), FLOAT(-0.8289999961853027), FLOAT(133.697998046875)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(0.6329998970031738), FLOAT(-0.0), FLOAT(-1.2859997749328613), FLOAT(191.0009765625)])
    CallFunction("chr_look_chr", [INT(0), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(1), INT(11133), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTemuneEnd', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSquatLoop', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(40301), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(40301), INT(11133), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(65535), '<C1>A Médica de Beco Isabelle prestou cuidados', INT(10), 'incrivelmente eficientes aos feridos.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41302), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.7239999771118164), FLOAT(0.7019999027252197), FLOAT(-2.5260000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.734996795654297), FLOAT(-29.65599822998047), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4489998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.6659998893737793), FLOAT(1.2819995880126953), FLOAT(-2.3259992599487305), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.923999786376953), FLOAT(-23.18000030517578), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvSquatEnd', INT(-1), FLOAT(1.0)])
    CallFunction("PARTY_FACE", ['#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11133), '#E_0#M_A#B_0'])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(11122), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Você é impressionante mesmo, Isabelle. Se importa de me ensinar', INT(10), 'um pouco disso na próxima vez?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.7630000114440918), FLOAT(1.3819999694824219), FLOAT(0.8329999446868896), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.777000427246094), FLOAT(36.74598693847656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5029993057250977), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(8), INT(11133), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvTekosiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8), '<#E_0#M_0#B_0>', 'Parece que o chi de todo mundo tá fluindo bem. Esse é o', INT(10), 'poder das ervas, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(5850), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(5850), INT(11133), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(5850), '<#E[8888888881]#M_0#B_0>', 'Você não parece ter licença, doutora... Mas vou', INT(10), 'fingir que não vi nada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5850), '<#E_0#M_0#B_0>', 'Incluindo o fato de que está operando no', INT(10), 'Distrito Blacklight.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.620999813079834), FLOAT(1.364999771118164), FLOAT(-0.7359998226165771), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.376998901367188), FLOAT(178.7459716796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9389991760253906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(11133), INT(5850), FLOAT(0.5999999046325684)])
    CallFunction("chr_turn_to", [INT(11133), FLOAT(354.137939453125), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_A#B_0>', 'Obrigada por ser tão compreensível. Tenho que dizer, isso', INT(10), 'é bem prático, não é?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_turn", [INT(11133)])
    CallFunction("CHR_LOOK_RESET", [INT(11133), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvEnzetu', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_4#M_4#B_0>', 'É uma ótima maneira de ganhar dinheiro sem culpa em cima dos', INT(10), 'sobreviventes.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.4119997024536133), FLOAT(1.2699999809265137), FLOAT(-0.17899996042251587), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.830999374389648), FLOAT(26.113998413085938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHookaki', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_0#B_0>', 'A-Ahaha...'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(11), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("CHR_HEAD_YES", [INT(11), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11), '<#E[999999999,[autoE8]]#M_A#B_0>', 'Não sei se concordo com o seu jeito de fazer', INT(10), 'as coisas, mas não nego que ajuda ter alguém', INT(10), 'de confiança nessas situações...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.19499999284744263), FLOAT(1.2699999809265137), FLOAT(-1.434000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.676998138427734), FLOAT(-133.0780029296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2880001068115234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11133), INT(11122), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvEnzetuEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_0#B_0>', 'Posso contar com você pra cuidar da clínica, Maja?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(11122), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(11122), INT(0), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(11122), '<#E_0#M_0#B_0>', 'Eu... suponho que tudo bem. Vai ajudar o', INT(10), 'spriggan e os assistentes dele?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.4609999656677246), FLOAT(1.4029998779296875), FLOAT(-0.8689999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.6449995040893555), FLOAT(30.582000732421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(11133), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvTeburi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_0#M_0#B_0>', 'Sim. Achei que poderia lucrar com toda a diversão que eles atraem,', INT(10), 'sabe?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', "'Diversão', ela diz... Bom, tanto faz. Precisamos de toda a ajuda", INT(10), 'que conseguirmos aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(3.0399999618530273), FLOAT(1.4270000457763672), FLOAT(0.5309998989105225), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.00899887084961), FLOAT(23.949996948242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0739994049072266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(6), INT(2), 'AniCampWait2End', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', 'Com certeza há outros precisando de assistência, então', INT(10), 'vamos nos apressar.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0xe506
    set_current_function("SB_02C_05_01_END")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02C_05_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe557
    set_current_function("Gaya_A_110")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(25389), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_110

    CallFunction("sound_play_voice3D", [INT(65534), INT(25389), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xe5cc
    set_current_function("Gaya_A_111")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(25160), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_111

    CallFunction("sound_play_voice3D", [INT(65534), INT(25160), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()