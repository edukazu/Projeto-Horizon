from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0702",
	varin= [],
	varout= [],
    )
    add_function(
	name= "DOF_OFF",
	input_args  = [],
	output_args = [],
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
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TRACKING_EVENT_END_FOOTER",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TRACKING_EVENT_END_HEADER",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TRACKING_TEST",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TRACKING_TEST_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TRACKING_TEST_GOAL",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TRACKING_TEST_GOAL_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TrackingFunction",
	input_args  = [UNDEF(0x1)],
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
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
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
	name= "chr_turn_to_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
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
	name= "event_load_anime_clip",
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
	name= "game_end_tracking",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_start_tracking",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [FLOAT(1.0)],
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_clear",
	input_args  = [UNDEF(0x9)],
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
	name= "screen_dof_set_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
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
#original file addr: 0x2a14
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
#original file addr: 0x2a26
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
#original file addr: 0x2a3c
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
#original file addr: 0x2a52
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
#original file addr: 0x2a6d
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
#original file addr: 0x2a83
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
#original file addr: 0x2aad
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
#original file addr: 0x2ac8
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
#original file addr: 0x2afc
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
#original file addr: 0x2b26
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
#original file addr: 0x2b3c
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
#original file addr: 0x2b66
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
#original file addr: 0x2b7c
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
#original file addr: 0x2b92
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
#original file addr: 0x2bb7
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
#original file addr: 0x2bdc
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
#original file addr: 0x2c01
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
#original file addr: 0x2c30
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
#original file addr: 0x2c5f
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
#original file addr: 0x2c84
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
#original file addr: 0x2ca9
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
#original file addr: 0x2cc4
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
#original file addr: 0x2ce9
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
#original file addr: 0x2d0e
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
#original file addr: 0x2d24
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
#original file addr: 0x2d31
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
#original file addr: 0x2d6a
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
#original file addr: 0x2d80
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
#original file addr: 0x2d8d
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
#original file addr: 0x2da4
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
#original file addr: 0x2dba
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
#original file addr: 0x2dd5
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
#original file addr: 0x2e09
    set_current_function("EMO_PA")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e48
    set_current_function("EMO_HATENA")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HATENA

    CallFunction("chr_show_emotion", [INT(25), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e87
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ec6
    set_current_function("party_clear")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_clear

    Command("Cmd_party_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2edc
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
#original file addr: 0x2efc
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
#original file addr: 0x2f1b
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
#original file addr: 0x2f42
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
#original file addr: 0x2f5a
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
#original file addr: 0x2f67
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
#original file addr: 0x2f87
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
#original file addr: 0x2f94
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
#original file addr: 0x2fb9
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
#original file addr: 0x2fcf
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
#original file addr: 0x2ff4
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
#original file addr: 0x3014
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
#original file addr: 0x3021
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
#original file addr: 0x3033
    set_current_function("game_start_tracking")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_start_tracking

    Command("Cmd_achievements_09", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3058
    set_current_function("game_end_tracking")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

#Instructions game_end_tracking

    Command("Cmd_achievements_0A", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3065
    set_current_function("DOF_OFF")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions DOF_OFF

    CallFunction("screen_dof_set_enable", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3083
    set_current_function("HELP_SHOW")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions HELP_SHOW

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_0", isfalse(LoadResult(0)))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_0")

    JumpWhenFalse("Loc_1", and_(LoadVar("PARAM_0"), INT(16)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_3")])
    AssignVar("VAR_4", LoadResult(0))
    AssignVar("VAR_5", equal(LoadVar("PARAM_2"), INT(0)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_2")])
    AssignVar("VAR_4", or2(TopVar("VAR_4"), or3(TopVar("VAR_5"), LoadResult(0))))
    AssignVar("VAR_5", equal(LoadVar("PARAM_1"), INT(0)))
    CallFunction("ui_is_help_unlock", [LoadVar("PARAM_1")])
    JumpWhenFalse("Loc_1", or2(TopVar("VAR_4"), or3(TopVar("VAR_5"), LoadResult(0))))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_1")

    JumpWhenFalse("Loc_2", isfalse(and_(LoadVar("PARAM_0"), INT(1))))
    CallFunction("sound_play_se", [INT(40460), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])

    Label("Loc_2")

    JumpWhenFalse("Loc_3", and_(LoadVar("PARAM_0"), INT(2)))
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_3")

    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("flag", [INT(3)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JumpWhenFalse("Loc_4", isfalse(and_(LoadVar("PARAM_0"), INT(4))))
    CallFunction("set_flag", [INT(3)])

    Label("Loc_4")

    CallFunction("ui_show_help", [LoadVar("PARAM_3"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])
    JumpWhenFalse("Loc_5", LoadVar("PARAM_2"))
    CallFunction("ui_show_help", [LoadVar("PARAM_2"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", LoadVar("PARAM_1"))
    CallFunction("ui_show_help", [LoadVar("PARAM_1"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_6")

    CallFunction("ui_close_help", [])
    JumpWhenFalse("Loc_7", and_(LoadVar("PARAM_0"), INT(2)))
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", LoadVar("VAR_4"))
    CallFunction("set_flag", [INT(3)])
    JUMP('Loc_9')

    Label("Loc_8")

    CallFunction("reset_flag", [INT(3)])

    Label("Loc_9")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33c4
    set_current_function("TRACKING_EVENT_END_HEADER")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TRACKING_EVENT_END_HEADER

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunction("fade_out", [INT(0), INT(0), FLOAT(0.2999999523162842), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("game_start_tracking", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x347a
    set_current_function("TRACKING_EVENT_END_FOOTER")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(78), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(389), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd2', UNDEF(0x0)],
    )

#Instructions TRACKING_EVENT_END_FOOTER

    CallFunction("HELP_SHOW", [INT(116), INT(0), INT(0), INT(16)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("set_flag", [INT(78)])
    CallFunction("set_flag", [INT(389)])
    CallFunctionFromAnotherScript("system", "OnEventEnd2", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x351f
    set_current_function("Init")
    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['t_npc_a0702', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_a0702'])
    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3573
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x358b
    set_current_function("TRACKING_TEST")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9992), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-68.97000122070312), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-0.8450000286102295), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(-55.65199279785156), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-11.664997100830078), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-66.79998779296875), UNDEF(0x0), FLOAT(1.4499998092651367), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.799999237060547), UNDEF(0x0), FLOAT(-164.39996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.437999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-66.13299560546875), UNDEF(0x0), FLOAT(1.428999900817871), UNDEF(0x0), FLOAT(-1.11899995803833), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.599998474121094), UNDEF(0x0), FLOAT(127.79998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.437999725341797), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-67.24298095703125), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-0.8450000286102295), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(-55.65199279785156), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-8.510997772216797), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(-55.65199279785156), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-4.934999465942383), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(-51.87998962402344), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-2.1469993591308594), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), 'Hmm? ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Is that Secretary Cleo?', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), 'Strange to see you here.', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), "I'll follow you...", UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TRACKING_TEST

    CallFunction("EVENT_BEGIN", [INT(9992)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(11300), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(11300), INT(2)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-68.97000122070312), FLOAT(-0.009999997913837433), FLOAT(-0.8450000286102295), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(11300), FLOAT(-55.65199279785156), FLOAT(-0.009999997913837433), FLOAT(-11.664997100830078), FLOAT(0.0)])
    CallFunction("camera_lookat", [FLOAT(-66.79998779296875), FLOAT(1.4499998092651367), FLOAT(-0.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.799999237060547), FLOAT(-164.39996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.437999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("event_skip_enable", [])
    CallFunction("camera_lookat", [FLOAT(-66.13299560546875), FLOAT(1.428999900817871), FLOAT(-1.11899995803833), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.599998474121094), FLOAT(127.79998779296875), FLOAT(-0.0), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.437999725341797), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-67.24298095703125), FLOAT(-0.009999997913837433), FLOAT(-0.8450000286102295), FLOAT(1.0), INT(6), INT(0)])
    CallFunction("chr_curve_reset", [INT(11300)])
    CallFunction("chr_curve_add", [INT(11300), FLOAT(-55.65199279785156), FLOAT(-0.009999997913837433), FLOAT(-8.510997772216797)])
    CallFunction("chr_curve_add", [INT(11300), FLOAT(-55.65199279785156), FLOAT(-0.009999997913837433), FLOAT(-4.934999465942383)])
    CallFunction("chr_curve_add", [INT(11300), FLOAT(-51.87998962402344), FLOAT(-0.009999997913837433), FLOAT(-2.1469993591308594)])
    CallFunction("chr_curve_to", [INT(11300), FLOAT(1.0), INT(6), INT(0)])
    CallFunction("DOF_OFF", [])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', 'Hmm? ', INT(10), 'Aquele é o Secretário Cleo?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', 'Estranho ver você aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', 'Vou te seguir...'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3a3b
    set_current_function("TRACKING_TEST_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-68.35198974609375), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-0.8499999046325684), UNDEF(0x0), FLOAT(90.63198852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8809995651245117), UNDEF(0x0), FLOAT(90.67599487304688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), 'Path_Tracking', UNDEF(0x0), 'map.TrackingFunction', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Let's follow Secretary Cleo.", UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>If you get too close to Secretary Cleo, ', UNDEF(0x0), INT(10), UNDEF(0x0), 'he will notice you.', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Also, if you move too far away from Secretary Cleo,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you will lose ', UNDEF(0x0), INT(10), UNDEF(0x0), 'sight of him.', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>To avoid being noticed or lost ', UNDEF(0x0), INT(10), UNDEF(0x0), 'follow carefully.', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TRACKING_TEST_END

    CallFunction("chr_set_pos", [INT(0), FLOAT(-68.35198974609375), FLOAT(-0.009999997913837433), FLOAT(-0.8499999046325684), FLOAT(90.63198852539062)])
    CallFunction("camera_rotate", [FLOAT(3.8809995651245117), FLOAT(90.67599487304688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("TRACKING_EVENT_END_HEADER", [INT(11300), 'Path_Tracking', 'map.TrackingFunction'])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Vamos seguir o Secretário Cleo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Se você chegar muito perto do Secretário Cleo, ', INT(10), 'ele vai te notar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Além disso, se você se afastar demais do Secretário Cleo,', INT(10), 'você vai perdê-lo ', INT(10), 'de vista.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Para evitar ser notado ou perdido, ', INT(10), 'siga com cuidado.'])
    CallFunction("wait_prompt", [])
    CallFunction("TRACKING_EVENT_END_FOOTER", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3bf5
    set_current_function("TrackingFunction")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleSowasowa', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleLook', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(-1000.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(43003), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Secretary Cleo has run away from me...', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-68.35198974609375), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-0.8499999046325684), UNDEF(0x0), FLOAT(90.63198852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), 'Path_Tracking', UNDEF(0x0), 'map.TrackingFunction', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(43003), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>I've lost track of Secretary Cleo...", UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(9521), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['TRACKING_TEST_GOAL', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-68.35198974609375), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(-0.8499999046325684), UNDEF(0x0), FLOAT(90.63198852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), 'Path_Tracking', UNDEF(0x0), 'map.TrackingFunction', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9521), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['TRACKING_TEST_GOAL', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleSowasowa', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

#Instructions TrackingFunction

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("EMO_HATENA", [INT(11300), INT(0), INT(0), INT(0), FLOAT(1.0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_16"))
    CallFunction("rand", [FLOAT(0.09999999403953552), FLOAT(0.5)])
    CallFunctionWithoutReturnAddr("wait", [LoadResult(0)])

    Label("Loc_16")

    CallFunction("chr_turn_to_chr", [INT(11300), INT(65533), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(11300)])
    CallFunction("rand", [INT(0), INT(100)])
    JumpWhenFalse("Loc_11", greaterthan(LoadResult(0), INT(50)))
    Command("SetAnimation", [INT(11300), INT(2), 'AniMobIdleSowasowa', FLOAT(0.3999999761581421), FLOAT(1.5)])
    JUMP('Loc_12')

    Label("Loc_11")

    Command("SetAnimation", [INT(11300), INT(2), 'AniMobIdleLook', FLOAT(0.3999999761581421), FLOAT(1.5)])

    Label("Loc_12")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_17"))
    CallFunction("rand", [FLOAT(2.0), FLOAT(3.5)])
    CallFunctionWithoutReturnAddr("wait", [LoadResult(0)])

    Label("Loc_17")

    Command("SetAnimation", [INT(11300), INT(2), 'AniWait', FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(11300), INT(2), 'AniEvSian', FLOAT(0.3999999761581421)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_18"))
    CallFunction("rand", [FLOAT(1.5), FLOAT(2.0)])
    CallFunctionWithoutReturnAddr("wait", [LoadResult(0)])

    Label("Loc_18")

    Command("SetAnimation", [INT(11300), INT(2), 'AniEvSianEnd', FLOAT(0.3999999761581421)])
    CallFunction("wait_terminate", [INT(11300), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    JUMP('Loc_13')

    Label("Loc_10")

    JumpWhenFalse("Loc_14", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("set_flag", [INT(1)])
    CallFunction("chr_turn_to_chr", [INT(11300), INT(65533), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(11300)])
    CallFunction("EMO_BIKKURI", [INT(11300), INT(0), INT(0), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(11300), INT(2), 'AniEvOdoroki', FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_move_forward", [INT(11300), FLOAT(-1000.0), FLOAT(4.0), INT(6), INT(8)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_set_alpha", [INT(11300), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(43003), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>O Secretário Cleo fugiu de mim...'])
    CallFunction("wait_prompt", [])
    CallFunction("game_end_tracking", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-68.35198974609375), FLOAT(-0.009999997913837433), FLOAT(-0.8499999046325684), FLOAT(90.63198852539062)])
    CallFunction("game_start_tracking", [INT(11300), 'Path_Tracking', 'map.TrackingFunction', FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("reset_flag", [INT(1)])
    JUMP('Loc_13')

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("set_flag", [INT(1)])
    CallFunction("chr_set_alpha", [INT(11300), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(43003), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Perdi o rastro do Secretário Cleo...'])
    CallFunction("wait_prompt", [])
    CallFunction("reset_flag", [INT(9521)])
    CallFunction("map_event_box_set_enable", ['TRACKING_TEST_GOAL', INT(0)])
    CallFunction("game_end_tracking", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-68.35198974609375), FLOAT(-0.009999997913837433), FLOAT(-0.8499999046325684), FLOAT(90.63198852539062)])
    CallFunction("game_start_tracking", [INT(11300), 'Path_Tracking', 'map.TrackingFunction', FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("reset_flag", [INT(1)])
    JUMP('Loc_13')

    Label("Loc_15")

    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("set_flag", [INT(9521)])
    CallFunction("map_event_box_set_enable", ['TRACKING_TEST_GOAL', INT(1)])
    Command("SetAnimation", [INT(11300), INT(2), 'AniMobIdleSowasowa', FLOAT(0.3999999761581421), FLOAT(1.5)])

    Label("Loc_13")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4361
    set_current_function("TRACKING_TEST_GOAL")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9993), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(29.347999572753906), UNDEF(0x0), FLOAT(3.989999771118164), UNDEF(0x0), FLOAT(-5.102998733520508), UNDEF(0x0), FLOAT(164.011962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(11300), UNDEF(0x0), FLOAT(33.11000061035156), UNDEF(0x0), FLOAT(3.989999771118164), UNDEF(0x0), FLOAT(-10.347999572753906), UNDEF(0x0), FLOAT(84.27999877929688), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.225997924804688), UNDEF(0x0), FLOAT(5.495998382568359), UNDEF(0x0), FLOAT(-4.8639984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.599998474121094), UNDEF(0x0), FLOAT(132.39996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.809000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11300), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleSowasowa', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.57599639892578), UNDEF(0x0), FLOAT(5.495998382568359), UNDEF(0x0), FLOAT(-5.7239990234375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.19999885559082), UNDEF(0x0), FLOAT(146.39996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.809000015258789), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), 'Secretary Cleo...', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), "You're having fun tonight. ", UNDEF(0x0), INT(10), UNDEF(0x0), "I'll pretend I didn't see you as the same guy.", UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TRACKING_TEST_GOAL

    CallFunction("EVENT_BEGIN", [INT(9993)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(11300), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(11300), INT(2)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(29.347999572753906), FLOAT(3.989999771118164), FLOAT(-5.102998733520508), FLOAT(164.011962890625)])
    CallFunction("chr_set_pos", [INT(11300), FLOAT(33.11000061035156), FLOAT(3.989999771118164), FLOAT(-10.347999572753906), FLOAT(84.27999877929688)])
    CallFunction("camera_lookat", [FLOAT(29.225997924804688), FLOAT(5.495998382568359), FLOAT(-4.8639984130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.599998474121094), FLOAT(132.39996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.809000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11300), INT(2), 'AniMobIdleSowasowa', FLOAT(0.3999999761581421), FLOAT(1.5)])
    CallFunction("event_skip_enable", [])
    CallFunction("DOF_OFF", [])
    CallFunction("camera_lookat", [FLOAT(28.57599639892578), FLOAT(5.495998382568359), FLOAT(-5.7239990234375), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.19999885559082), FLOAT(146.39996337890625), FLOAT(-0.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.809000015258789), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', 'Secretário Cleo...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', 'Você está se divertindo hoje à noite. ', INT(10), 'Vou fingir que não vi que você é o mesmo cara.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x46e8
    set_current_function("TRACKING_TEST_GOAL_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(28.55500030517578), UNDEF(0x0), FLOAT(3.989999771118164), UNDEF(0x0), FLOAT(-5.395999908447266), UNDEF(0x0), FLOAT(164.011962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3999996185302734), UNDEF(0x0), FLOAT(162.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TRACKING_TEST_GOAL_END

    CallFunction("chr_set_pos", [INT(0), FLOAT(28.55500030517578), FLOAT(3.989999771118164), FLOAT(-5.395999908447266), FLOAT(164.011962890625)])
    CallFunction("camera_rotate", [FLOAT(2.3999996185302734), FLOAT(162.199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()