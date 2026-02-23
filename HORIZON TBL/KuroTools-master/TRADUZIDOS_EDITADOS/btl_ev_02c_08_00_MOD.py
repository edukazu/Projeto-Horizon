from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "btl_ev_02c_08_00",
	varin= [['is_play_voice_simeon', UNDEF(0x0)],['is_play_voice_rosalie', UNDEF(0x0)],['is_play_gaya_voice', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "BTL_HELP_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "BattleCommandBegin",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattleDead",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattleEnd",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattleInit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattleSetting",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattleStart",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "avoice_is_play",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "btl_force_end",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_get_sys_info",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_register_hp_stopper",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_set_condition",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0), INT(0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_show_rule_dialog",
	input_args  = [UNDEF(0x2), UNDEF(0x2)],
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
	name= "game_set_pause",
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

#-------------------------
#original file addr: 0xe94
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
#original file addr: 0xea6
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
#original file addr: 0xebc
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
#original file addr: 0xed2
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
#original file addr: 0xee8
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
#original file addr: 0xf03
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
#original file addr: 0xf28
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
#original file addr: 0xf4d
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
#original file addr: 0xf63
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
#original file addr: 0xf9c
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
#original file addr: 0xfb3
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
#original file addr: 0xfce
    set_current_function("btl_get_sys_info")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_get_sys_info

    Command("Cmd_btl_1D", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfe0
    set_current_function("btl_set_condition")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(58), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_set_condition

    Command("Cmd_btl_3A", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1019
    set_current_function("btl_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(96), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_set_flag

    Command("Cmd_btl_60", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102b
    set_current_function("btl_force_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_force_end

    Command("Cmd_btl_6B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1041
    set_current_function("btl_register_hp_stopper")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(123), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_register_hp_stopper

    Command("Cmd_Auto_Fix_13_123", [INT(0), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1067
    set_current_function("btl_show_rule_dialog")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_show_rule_dialog

    Command("Cmd_Auto_Fix_13_131", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1082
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
#original file addr: 0x1099
    set_current_function("avoice_is_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(20), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions avoice_is_play

    Command("Cmd_Auto_Fix_20_4", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10ab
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
#original file addr: 0x10d0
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
#original file addr: 0x10f0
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
#original file addr: 0x10fd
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
#original file addr: 0x110f
    set_current_function("game_set_pause")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(50), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_set_pause

    Command("Cmd_Auto_Fix_28_50", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1125
    set_current_function("BTL_HELP_SHOW")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

#Instructions BTL_HELP_SHOW

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_0", isfalse(LoadResult(0)))
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_0")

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

    JumpWhenFalse("Loc_2", and_(LoadVar("PARAM_0"), INT(8)))
    CallFunction("game_set_pause", [and_(or1(or1(INT(119), INT(2)), INT(128)), xor1(INT(16)))])

    Label("Loc_2")

    JumpWhenFalse("Loc_3", isfalse(and_(LoadVar("PARAM_0"), INT(1))))
    CallFunction("sound_play_se", [INT(40460), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])

    Label("Loc_3")

    JumpWhenFalse("Loc_4", isfalse(and_(LoadVar("PARAM_0"), INT(2))))
    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_4")

    JumpWhenFalse("Loc_5", isfalse(and_(LoadVar("PARAM_0"), INT(4))))
    CallFunction("set_flag", [INT(105)])

    Label("Loc_5")

    CallFunction("ui_show_help", [LoadVar("PARAM_3"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])
    JumpWhenFalse("Loc_6", LoadVar("PARAM_2"))
    CallFunction("ui_show_help", [LoadVar("PARAM_2"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", LoadVar("PARAM_1"))
    CallFunction("ui_show_help", [LoadVar("PARAM_1"), FLOAT(-1.0), FLOAT(-1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_wait_button", [INT(1650), INT(980), INT(1), INT(1005)])

    Label("Loc_7")

    CallFunction("ui_close_help", [])
    JumpWhenFalse("Loc_8", and_(LoadVar("PARAM_0"), INT(8)))
    CallFunction("game_set_pause", [INT(0)])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", isfalse(and_(LoadVar("PARAM_0"), INT(2))))
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", isfalse(and_(LoadVar("PARAM_0"), INT(4))))
    CallFunction("reset_flag", [INT(105)])

    Label("Loc_10")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x148e
    set_current_function("BattleInit")
#Instructions BattleInit

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x149a
    set_current_function("BattleSetting")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), 'Homem de Chapéu', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(180), UNDEF(0x0), 'Imitadora da Grimcat', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), 'Figura Mascarada', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(490), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(180), UNDEF(0x0), INT(37), UNDEF(0x0), INT(1), UNDEF(0x0), INT(255), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(37), UNDEF(0x0), INT(1), UNDEF(0x0), INT(255), UNDEF(0x0)],
    )

#Instructions BattleSetting

    CallFunction("chr_set_display_name", [INT(176), 'Homem de Chapéu'])
    CallFunction("chr_set_display_name", [INT(180), 'Imitadora da Grimcat'])
    CallFunction("chr_set_display_name", [INT(179), 'Figura Mascarada'])
    AssignVar("VAR_1", INT(0))
    STORE32(0)
    AssignVar("VAR_1", INT(0))
    STORE32(1)
    AssignVar("VAR_1", INT(0))
    STORE32(2)
    CallFunction("chr_set_flag", [INT(179), or1(INT(65536), INT(8))])
    CallFunction("reset_flag", [INT(490)])
    CallFunction("btl_register_hp_stopper", [INT(180), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(176), INT(1), INT(0)])
    CallFunction("btl_set_condition", [INT(180), INT(37), INT(1), INT(255), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("btl_set_condition", [INT(176), INT(37), INT(1), INT(255), INT(0), INT(0), INT(0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1635
    set_current_function("BattleStart")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlsys.BattleStart', UNDEF(0x0), INT(4), UNDEF(0x0), INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['Derrote a Imitadora da Grimcat', UNDEF(0x0), 'Force o Homem de Chapéu a recuar', UNDEF(0x0)],
    )

#Instructions BattleStart

    CallFunctionFromAnotherScript("btlsys", "BattleStart", [INT(4), INT(176)])
    CallFunction("btl_show_rule_dialog", ['Derrote a Imitadora da Grimcat', 'Force o Homem de Chapéu a recuar'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x167d
    set_current_function("BattleCommandBegin")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2044), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2045), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2046), UNDEF(0x0)],
    )

#Instructions BattleCommandBegin

    CallFunction("chr_info", [INT(65517), INT(17)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    CallFunction("BTL_HELP_SHOW", [INT(131), INT(0), INT(0), INT(0)])

    Label("Loc_11")

    AssignVar("VAR_0", isfalse(Load32(0)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(176))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2044), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(0)
    JUMP('Loc_13')

    Label("Loc_12")

    AssignVar("VAR_0", isfalse(Load32(1)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(180))))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(8))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2045), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(1)
    JUMP('Loc_13')

    Label("Loc_14")

    AssignVar("VAR_0", isfalse(Load32(2)))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(16))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2046), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(2)

    Label("Loc_13")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x188d
    set_current_function("BattleDead")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(83), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions BattleDead

    AssignVar("VAR_1", equal(LoadVar("PARAM_0"), INT(180)))
    CallFunction("chr_info", [INT(176), INT(21)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    AssignVar("VAR_1", '//---------------------------------------------------------------------')
    POP2(1)
    AssignVar("VAR_1", ' Simeon ainda está vivo, mas')
    POP2(1)
    AssignVar("VAR_1", ' A batalha termina quando a Falsa Grimcat morre')
    POP2(1)
    AssignVar("VAR_1", '//---------------------------------------------------------------------')
    POP2(1)
    CallFunction("btl_set_flag", [INT(1024)])
    CallFunction("btl_force_end", [INT(1)])
    CallFunction("set_flag", [INT(83)])
    CallFunction("reset_flag", [INT(3)])

    Label("Loc_15")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x195a
    set_current_function("BattleEnd")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(490), UNDEF(0x0)],
    )

#Instructions BattleEnd

    AssignVar("VAR_0", '撤退チェック')
    POP2(1)
    CallFunction("chr_info", [INT(176), INT(21)])
    JumpWhenFalse("Loc_16", LoadResult(0))
    AssignVar("VAR_0", 'シメオンが撤退している')
    POP2(1)
    CallFunction("set_flag", [INT(490)])

    Label("Loc_16")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()