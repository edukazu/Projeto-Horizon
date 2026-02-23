from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "btl_sb_03gi_01_00",
	varin= [['is_play_start_voice', UNDEF(0x0)],['is_play_hp_half_voice', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "BattleDead",
	input_args  = [UNDEF(0x1)],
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

#-------------------------
#original file addr: 0x49c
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
#original file addr: 0x4b2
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
#original file addr: 0x4c8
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
#original file addr: 0x4df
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
#original file addr: 0x505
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
#original file addr: 0x520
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
#original file addr: 0x537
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
#original file addr: 0x54f
    set_current_function("BattleInit")
#Instructions BattleInit

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x55b
    set_current_function("BattleSetting")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1411), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1411), UNDEF(0x0)],
    )

#Instructions BattleSetting

    AssignVar("VAR_1", INT(0))
    STORE32(0)
    AssignVar("VAR_1", INT(0))
    STORE32(1)
    CallFunction("reset_flag", [INT(1411)])
    CallFunction("btl_register_hp_stopper", [INT(62990), INT(1), INT(1411)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5c1
    set_current_function("BattleStart")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.FdungeonBossVoicePlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlsys.BattleStart', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = ['Derrote o inimigo', UNDEF(0x0), "Vença sem que ninguém seja nocauteado", UNDEF(0x0)],
    )

#Instructions BattleStart

    CallFunction("set_flag", [INT(35)])
    CallFunctionFromAnotherScript("system", "FdungeonBossVoicePlay", [])
    CallFunctionFromAnotherScript("btlsys", "BattleStart", [INT(-1)])
    CallFunction("reset_flag", [INT(35)])
    CallFunction("btl_show_rule_dialog", ['Derrote o inimigo', "Vença sem que ninguém seja nocauteado"])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x645
    set_current_function("BattleTurnBegin")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2049), UNDEF(0x0)],
    )

#Instructions BattleTurnBegin

    AssignVar("VAR_0", isfalse(Load32(0)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(62990))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2049), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(0)

    Label("Loc_0")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6d5
    set_current_function("BattleTurnEnd")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2050), UNDEF(0x0)],
    )

#Instructions BattleTurnEnd

    AssignVar("VAR_0", isfalse(Load32(1)))
    CallFunction("chr_info", [INT(65517), INT(17)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("chr_info", [INT(62990), INT(10)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), lowerthan(LoadResult(0), FLOAT(0.5))))
    CallFunction("chr_info", [INT(62990), INT(10)])
    JumpWhenFalse("Loc_1", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), FLOAT(0.0))))
    CallFunction("avoice_play", [INT(2050), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(1)

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x792
    set_current_function("BattleDead")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2051), UNDEF(0x0)],
    )

#Instructions BattleDead

    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_0"), INT(62990)))
    CallFunction("avoice_play", [INT(2051), INT(0)])

    Label("Loc_2")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()