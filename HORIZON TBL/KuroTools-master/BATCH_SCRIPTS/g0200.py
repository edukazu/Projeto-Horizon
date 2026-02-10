from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "g0200",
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
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x7f8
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
#original file addr: 0x822
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82b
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
#original file addr: 0x852
    set_current_function("OBJECT_setting")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_2', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_3', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_4', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_9', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_10', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_11', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_3_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_2', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_3', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_4', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_9', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_10', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_11', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_obj_play_animeclip", ['stage1_3_1', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_3_2', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_3_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_3_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_3_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_3_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_3_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_2', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_3', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_4', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_1', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_2', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_9', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_10', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_11', 'on_off_1', INT(0), INT(1), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()