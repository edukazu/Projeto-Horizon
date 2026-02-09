from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "btl_ev_00_03_00",
	varin= [['is_play_start_voice_feri', UNDEF(0x0)],['is_play_start_voice_crow', UNDEF(0x0)],['is_play_start_voice_rufus', UNDEF(0x0)],['is_play_start_voice_kevin', UNDEF(0x0)],['is_play_bltz_voice_kevin', UNDEF(0x0)],['is_play_hp_half_voice_rufus', UNDEF(0x0)],['is_anti_scommand_help_after', UNDEF(0x0)]],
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
	name= "BattleInit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattlePreEnd",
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
	name= "BattleTurnBegin",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BattleTurnEnd",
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
	name= "btl_add_bltz_partner_candidate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_chr_check_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_chr_set_at_delay",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_get_chr_info",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "btl_give_at_bonus",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0), INT(1)],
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
#original file addr: 0x1214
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
#original file addr: 0x1226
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
#original file addr: 0x123c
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
#original file addr: 0x1252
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
#original file addr: 0x1268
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
#original file addr: 0x1283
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
#original file addr: 0x12a8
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
#original file addr: 0x12cd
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
#original file addr: 0x12e3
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
#original file addr: 0x131c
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
#original file addr: 0x1333
    set_current_function("btl_get_chr_info")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_get_chr_info

    Command("Cmd_btl_1C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x134a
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
#original file addr: 0x135c
    set_current_function("btl_chr_set_at_delay")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_chr_set_at_delay

    Command("Cmd_btl_3F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1377
    set_current_function("btl_chr_check_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(82), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_chr_check_flag

    Command("Cmd_btl_52", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x138e
    set_current_function("btl_add_bltz_partner_candidate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_add_bltz_partner_candidate

    Command("Cmd_Auto_Fix_13_121", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13a9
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
#original file addr: 0x13cf
    set_current_function("btl_give_at_bonus")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(126), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_give_at_bonus

    Command("Cmd_Auto_Fix_13_126", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13eb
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
#original file addr: 0x1406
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
#original file addr: 0x141d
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
#original file addr: 0x142f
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
#original file addr: 0x1454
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
#original file addr: 0x1474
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
#original file addr: 0x1481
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
#original file addr: 0x1493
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
#original file addr: 0x14a9
    set_current_function("BTL_HELP_SHOW")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(105), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1650), UNDEF(0x0), INT(980), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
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
#original file addr: 0x181e
    set_current_function("BattleInit")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions BattleInit

    CallFunction("btl_add_bltz_partner_candidate", [INT(5), INT(173)])
    CallFunction("btl_add_bltz_partner_candidate", [INT(6), INT(173)])
    CallFunction("btl_add_bltz_partner_candidate", [INT(22), INT(173)])
    CallFunction("btl_add_bltz_partner_candidate", [INT(24), INT(173)])
    CallFunction("chr_set_flag", [INT(173), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18c0
    set_current_function("BattleSetting")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(403), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1400), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1401), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1402), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1403), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1400), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1402), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1403), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1401), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions BattleSetting

    CallFunction("reset_flag", [INT(403)])
    AssignVar("VAR_1", INT(0))
    STORE32(0)
    AssignVar("VAR_1", INT(0))
    STORE32(1)
    AssignVar("VAR_1", INT(0))
    STORE32(2)
    AssignVar("VAR_1", INT(0))
    STORE32(3)
    AssignVar("VAR_1", INT(0))
    STORE32(4)
    AssignVar("VAR_1", INT(0))
    STORE32(5)
    AssignVar("VAR_1", INT(0))
    STORE32(6)
    CallFunction("reset_flag", [INT(1400)])
    CallFunction("reset_flag", [INT(1401)])
    CallFunction("reset_flag", [INT(1402)])
    CallFunction("reset_flag", [INT(1403)])
    CallFunction("btl_register_hp_stopper", [INT(5), INT(1), INT(1400)])
    CallFunction("btl_register_hp_stopper", [INT(22), INT(1), INT(1402)])
    CallFunction("btl_register_hp_stopper", [INT(24), INT(1), INT(1403)])
    CallFunction("btl_register_hp_stopper", [INT(6), INT(1), INT(1401)])
    CallFunction("btl_register_hp_stopper", [INT(5), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(22), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(24), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(6), INT(0), INT(0)])
    CallFunction("btl_chr_set_at_delay", [INT(2), INT(1)])
    CallFunction("btl_chr_set_at_delay", [INT(0), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b04
    set_current_function("BattleStart")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlsys.BattleStart', UNDEF(0x0), INT(4), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = ['Derrote todos os inimigos', UNDEF(0x0), 'Derrote o inimigo em 60 turnos', UNDEF(0x0)],
    )

#Instructions BattleStart

    CallFunction("btl_give_at_bonus", [INT(0), INT(18), INT(0)])
    CallFunctionFromAnotherScript("btlsys", "BattleStart", [INT(4), INT(6)])
    CallFunction("btl_show_rule_dialog", ['Derrote todos os inimigos', 'Derrote o inimigo em 60 turnos'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b70
    set_current_function("BattleTurnBegin")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(106), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(37), UNDEF(0x0)],
    )

#Instructions BattleTurnBegin

    CallFunction("chr_info", [INT(65534), INT(17)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("chr_info", [INT(5), INT(10)])
    AssignVar("VAR_1", loweroreq(LoadResult(0), FLOAT(0.5)))
    CallFunction("chr_info", [INT(22), INT(10)])
    AssignVar("VAR_1", or3(TopVar("VAR_1"), loweroreq(LoadResult(0), FLOAT(0.5))))
    CallFunction("chr_info", [INT(24), INT(10)])
    AssignVar("VAR_1", or3(TopVar("VAR_1"), loweroreq(LoadResult(0), FLOAT(0.5))))
    CallFunction("chr_info", [INT(6), INT(10)])
    JumpWhenFalse("Loc_11", or2(TopVar("VAR_0"), or3(TopVar("VAR_1"), loweroreq(LoadResult(0), FLOAT(0.5)))))
    CallFunction("reset_flag", [INT(106)])

    Label("Loc_11")

    CallFunction("btl_get_chr_info", [INT(65534), INT(13)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("chr_info", [INT(65534), INT(20)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("BTL_HELP_SHOW", [INT(37), INT(0), INT(0), INT(0)])

    Label("Loc_12")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ccf
    set_current_function("BattleCommandBegin")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2005), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2006), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2007), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2008), UNDEF(0x0)],
    )

#Instructions BattleCommandBegin

    CallFunction("chr_info", [INT(65534), INT(17)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("chr_info", [INT(5), INT(10)])
    AssignVar("VAR_1", loweroreq(LoadResult(0), FLOAT(0.5)))
    CallFunction("chr_info", [INT(22), INT(10)])
    AssignVar("VAR_1", or3(TopVar("VAR_1"), loweroreq(LoadResult(0), FLOAT(0.5))))
    CallFunction("chr_info", [INT(24), INT(10)])
    AssignVar("VAR_1", or3(TopVar("VAR_1"), loweroreq(LoadResult(0), FLOAT(0.5))))
    CallFunction("chr_info", [INT(6), INT(10)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_0"), or3(TopVar("VAR_1"), loweroreq(LoadResult(0), FLOAT(0.5)))))
    CallFunction("BTL_HELP_SHOW", [INT(30), INT(0), INT(0), INT(0)])

    Label("Loc_13")

    AssignVar("VAR_0", isfalse(Load32(0)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(2))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2005), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(0)
    JUMP('Loc_15')

    Label("Loc_14")

    AssignVar("VAR_0", isfalse(Load32(1)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(22))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_16", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2006), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(1)
    JUMP('Loc_15')

    Label("Loc_16")

    AssignVar("VAR_0", isfalse(Load32(3)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(23))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_17", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2007), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(3)
    JUMP('Loc_15')

    Label("Loc_17")

    AssignVar("VAR_0", isfalse(Load32(2)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(24))))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(16))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2008), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(2)

    Label("Loc_15")

    AssignVar("VAR_0", INT(0))
    STORE32(6)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2022
    set_current_function("BattleTurnEnd")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2017), UNDEF(0x0)],
    )

#Instructions BattleTurnEnd

    CallFunction("chr_info", [INT(65517), INT(0)])
    JumpWhenFalse("Loc_18", equal(LoadResult(0), INT(173)))
    CallFunction("BTL_HELP_SHOW", [INT(129), INT(0), INT(0), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(6)

    Label("Loc_18")

    CallFunction("btl_get_sys_info", [INT(9)])
    AssignVar("VAR_0", equal(LoadResult(0), INT(23)))
    CallFunction("btl_chr_check_flag", [INT(65517), or1(INT(268435456), INT(4194304))])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("BTL_HELP_SHOW", [INT(127), INT(0), INT(0), INT(0)])
    AssignVar("VAR_0", isfalse(Load32(4)))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2017), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(4)

    Label("Loc_19")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x215a
    set_current_function("BattlePreEnd")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlsys.BattlePreEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(403), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(403), UNDEF(0x0)],
    )

#Instructions BattlePreEnd

    CallFunctionFromAnotherScript("btlsys", "BattlePreEnd", [])
    CallFunction("btl_get_sys_info", [INT(7)])
    JumpWhenFalse("Loc_20", loweroreq(LoadResult(0), INT(60)))
    CallFunction("set_flag", [INT(403)])
    JUMP('Loc_21')

    Label("Loc_20")

    CallFunction("reset_flag", [INT(403)])

    Label("Loc_21")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()