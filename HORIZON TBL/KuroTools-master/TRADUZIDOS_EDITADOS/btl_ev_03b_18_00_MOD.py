from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "btl_ev_03b_18_00",
	varin= [['is_play_start_voice_rixia', UNDEF(0x0)],['is_play_start_voice', UNDEF(0x0)]],
	varout= [],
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
	name= "BattleTurnBegin",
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
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x4f4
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
#original file addr: 0x50a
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
#original file addr: 0x525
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
#original file addr: 0x53c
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
#original file addr: 0x54e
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
#original file addr: 0x574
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
#original file addr: 0x58f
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
#original file addr: 0x5a6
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
#original file addr: 0x5be
    set_current_function("BattleInit")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions BattleInit

    CallFunction("chr_set_flag", [INT(131), or1(INT(65536), INT(8))])
    CallFunction("chr_set_flag", [INT(164), or1(INT(65536), INT(8))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x614
    set_current_function("BattleSetting")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1433), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1435), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1433), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1435), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions BattleSetting

    AssignVar("VAR_1", INT(0))
    STORE32(0)
    AssignVar("VAR_1", INT(0))
    STORE32(1)
    CallFunction("reset_flag", [INT(1433)])
    CallFunction("reset_flag", [INT(1435)])
    CallFunction("btl_register_hp_stopper", [INT(62), INT(1), INT(1433)])
    CallFunction("btl_register_hp_stopper", [INT(14), INT(1), INT(1435)])
    CallFunction("btl_register_hp_stopper", [INT(62), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(14), INT(0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6fe
    set_current_function("BattleStart")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlsys.BattleStart', UNDEF(0x0), INT(4), UNDEF(0x0), INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = ['Derrote Yin e Lucrezia', UNDEF(0x0), "Vença sem que ninguém seja nocauteado", UNDEF(0x0)],
    )

#Instructions BattleStart

    CallFunctionFromAnotherScript("btlsys", "BattleStart", [INT(4), INT(62)])
    CallFunction("btl_show_rule_dialog", ['Derrote Yin e Lucrezia', "Vença sem que ninguém seja nocauteado"])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x746
    set_current_function("BattleTurnBegin")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2120), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2121), UNDEF(0x0)],
    )

#Instructions BattleTurnBegin

    AssignVar("VAR_0", isfalse(Load32(0)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(62))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2120), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(0)
    JUMP('Loc_1')

    Label("Loc_0")

    AssignVar("VAR_0", isfalse(Load32(1)))
    CallFunction("chr_info", [INT(65517), INT(17)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(8))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_1", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2121), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(1)

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()