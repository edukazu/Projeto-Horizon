from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d0491",
	varin= [],
	varout= [],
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
	name= "flag",
	input_args  = [UNDEF(0x1)],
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

#-------------------------
#original file addr: 0x200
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
#original file addr: 0x212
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
#original file addr: 0x228
    set_current_function("Init")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_0', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(601), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_1', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(602), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_2', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(603), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_3', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(604), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_4', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(605), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_5', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0491_0', UNDEF(0x0)],
    )

#Instructions Init

    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0491_0'])
    AssignVar("VAR_0", 'Floor１０\u3000ボス選出：\u3000初回orランダムＡ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("flag", [INT(601)])
    JumpWhenFalse("Loc_2", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0491_1'])
    AssignVar("VAR_0", 'Floor１０\u3000ボス選出：\u3000ランダムＢ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_2")

    CallFunction("flag", [INT(602)])
    JumpWhenFalse("Loc_3", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0491_2'])
    AssignVar("VAR_0", 'Floor１０\u3000ボス選出：\u3000ランダムＣ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_3")

    CallFunction("flag", [INT(603)])
    JumpWhenFalse("Loc_4", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0491_3'])
    AssignVar("VAR_0", 'Floor１３\u3000ボス選出：\u3000初回orランダムＡ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_4")

    CallFunction("flag", [INT(604)])
    JumpWhenFalse("Loc_5", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0491_4'])
    AssignVar("VAR_0", 'Floor１３\u3000ボス選出：\u3000ランダムＢ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_5")

    CallFunction("flag", [INT(605)])
    JumpWhenFalse("Loc_6", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0491_5'])
    AssignVar("VAR_0", 'Floor１３\u3000ボス選出：\u3000ランダムＣ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_6")

    CallFunction("map_load_mons_table", ['t_mon_d0491_0'])
    AssignVar("VAR_0", 'XXXXXXX\u3000ボス選出：\u3000エラー')
    POP2(1)

    Label("Loc_1")

    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x40c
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

    compile()

script()