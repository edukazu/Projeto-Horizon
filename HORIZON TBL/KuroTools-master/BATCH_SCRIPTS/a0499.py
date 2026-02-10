from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0499",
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
	name= "OBJECT_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "flag",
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
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x4bc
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
#original file addr: 0x4ce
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
#original file addr: 0x4e0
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
#original file addr: 0x4fb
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
#original file addr: 0x511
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
#original file addr: 0x527
    set_current_function("REINIT_MAPOBJ_GROUP_LOAD")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_LOAD

    CallFunction("map_group_reset_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x546
    set_current_function("REINIT_MAPOBJ_GROUP_NOLOAD")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_NOLOAD

    CallFunction("map_group_set_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x565
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x56e
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x595
    set_current_function("OBJECT_setting")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['SchoolFestival', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['Group_Aramis School_Festival', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['tree_01', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_02', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_03', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_01', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['tree_02', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_03', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_01', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_02', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['tree_03', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = ['c00dor00', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['SchoolFestival', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['Group_Aramis School_Festival', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['tree_01', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_02', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_03', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_01', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['tree_02', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_03', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_01', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['tree_02', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['tree_03', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = ['c00dor00', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['SchoolFestival'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['Group_Aramis School_Festival'])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_0", LoadResult(0))
    CallFunction("global_work", [INT(12)])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    JumpWhenTrue("Loc_1", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_2", equal(LoadResult(0), INT(19)))
    JUMP('Loc_3')

    Label("Loc_1")

    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['tree_01'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['tree_02'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['tree_03'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['tree_01'])
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['tree_02'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['tree_03'])
    JUMP('Loc_3')

    Label("Loc_2")

    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['tree_01'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['tree_02'])
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['tree_03'])
    JUMP('Loc_3')

    Label("Loc_3")

    CallFunction("map_obj_set_flag", ['c00dor00', INT(393216)])

    Label("Loc_0")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()