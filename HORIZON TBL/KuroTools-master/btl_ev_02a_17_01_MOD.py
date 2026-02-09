from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "btl_ev_02a_17_01",
	varin= [['is_play_start_voice_shizuna', UNDEF(0x0)],['is_play_start_voice', UNDEF(0x0)],['is_play_gaya_voice_1', UNDEF(0x0)],['is_play_gaya_voice_2', UNDEF(0x0)]],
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
#original file addr: 0x814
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
#original file addr: 0x82a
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
#original file addr: 0x840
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
#original file addr: 0x857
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
#original file addr: 0x869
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
#original file addr: 0x87b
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
#original file addr: 0x891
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
#original file addr: 0x8b7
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
#original file addr: 0x8d2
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
#original file addr: 0x8e9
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
#original file addr: 0x907
    set_current_function("BattleInit")
#Instructions BattleInit

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x913
    set_current_function("BattleSetting")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(491), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(492), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(493), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1416), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1417), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1418), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(1419), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1417), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1418), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1419), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1416), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions BattleSetting

    AssignVar("VAR_1", INT(0))
    STORE32(0)
    AssignVar("VAR_1", INT(0))
    STORE32(1)
    AssignVar("VAR_1", INT(0))
    STORE32(2)
    AssignVar("VAR_1", INT(0))
    STORE32(3)
    CallFunction("reset_flag", [INT(491)])
    CallFunction("reset_flag", [INT(492)])
    CallFunction("reset_flag", [INT(493)])
    CallFunction("reset_flag", [INT(1416)])
    CallFunction("reset_flag", [INT(1417)])
    CallFunction("reset_flag", [INT(1418)])
    CallFunction("reset_flag", [INT(1419)])
    CallFunction("btl_register_hp_stopper", [INT(13), INT(1), INT(1417)])
    CallFunction("btl_register_hp_stopper", [INT(153), INT(1), INT(1418)])
    CallFunction("btl_register_hp_stopper", [INT(9), INT(1), INT(1419)])
    CallFunction("btl_register_hp_stopper", [INT(12), INT(1), INT(1416)])
    CallFunction("btl_register_hp_stopper", [INT(13), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(153), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(9), INT(0), INT(0)])
    CallFunction("btl_register_hp_stopper", [INT(12), INT(0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb21
    set_current_function("BattleStart")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['btlsys.BattleStart', UNDEF(0x0), INT(4), UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = ['Derrote Shizuna', UNDEF(0x0), 'Derrote todos os inimigos exceto Shizuna', UNDEF(0x0)],
    )

#Instructions BattleStart

    CallFunctionFromAnotherScript("btlsys", "BattleStart", [INT(4), INT(12)])
    CallFunction("btl_show_rule_dialog", ['Derrote Shizuna', 'Derrote todos os inimigos exceto Shizuna'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb69
    set_current_function("BattleDead")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(83), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions BattleDead

    AssignVar("VAR_1", equal(LoadVar("PARAM_0"), INT(12)))
    CallFunction("chr_info", [INT(13), INT(21)])
    AssignVar("VAR_2", isfalse(LoadResult(0)))
    CallFunction("chr_info", [INT(153), INT(21)])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), isfalse(LoadResult(0))))
    CallFunction("chr_info", [INT(9), INT(21)])
    JumpWhenFalse("Loc_0", or2(TopVar("VAR_1"), or3(TopVar("VAR_2"), isfalse(LoadResult(0)))))
    AssignVar("VAR_1", '//---------------------------------------------------------------------')
    POP2(1)
    AssignVar("VAR_1", 'A batalha termina quando Shizuna morrer')
    POP2(1)
    AssignVar("VAR_1", '//---------------------------------------------------------------------')
    POP2(1)
    CallFunction("btl_set_flag", [INT(1024)])
    CallFunction("btl_force_end", [INT(1)])
    CallFunction("set_flag", [INT(83)])
    CallFunction("reset_flag", [INT(3)])

    Label("Loc_0")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc6c
    set_current_function("BattleTurnBegin")
    add_struct(
	id = 13,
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
	array2 = [INT(2063), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(65517), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2064), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2065), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2066), UNDEF(0x0)],
    )

#Instructions BattleTurnBegin

    AssignVar("VAR_0", isfalse(Load32(0)))
    CallFunction("chr_info", [INT(65517), INT(0)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), equal(LoadResult(0), INT(12))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_1", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2063), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(0)
    JUMP('Loc_2')

    Label("Loc_1")

    AssignVar("VAR_0", isfalse(Load32(1)))
    CallFunction("chr_info", [INT(65517), INT(17)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(8))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_3", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2064), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(1)
    JUMP('Loc_2')

    Label("Loc_3")

    AssignVar("VAR_0", isfalse(Load32(2)))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(16))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_4", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2065), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(2)
    JUMP('Loc_2')

    Label("Loc_4")

    AssignVar("VAR_0", isfalse(Load32(3)))
    CallFunction("btl_get_sys_info", [INT(7)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), greaterthan(LoadResult(0), INT(32))))
    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_2", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("avoice_play", [INT(2066), INT(0)])
    AssignVar("VAR_0", INT(1))
    STORE32(3)

    Label("Loc_2")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xea9
    set_current_function("BattleEnd")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(491), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(492), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(493), UNDEF(0x0)],
    )

#Instructions BattleEnd

    AssignVar("VAR_0", '撤退チェック')
    POP2(1)
    CallFunction("chr_info", [INT(13), INT(21)])
    JumpWhenFalse("Loc_5", LoadResult(0))
    AssignVar("VAR_0", 'クロガネが撤退している')
    POP2(1)
    CallFunction("set_flag", [INT(491)])

    Label("Loc_5")

    CallFunction("chr_info", [INT(153), INT(21)])
    JumpWhenFalse("Loc_6", LoadResult(0))
    AssignVar("VAR_0", 'アシュラッドが撤退している')
    POP2(1)
    CallFunction("set_flag", [INT(492)])

    Label("Loc_6")

    CallFunction("chr_info", [INT(9), INT(21)])
    JumpWhenFalse("Loc_7", LoadResult(0))
    AssignVar("VAR_0", 'キンケイドが撤退している')
    POP2(1)
    CallFunction("set_flag", [INT(493)])

    Label("Loc_7")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()