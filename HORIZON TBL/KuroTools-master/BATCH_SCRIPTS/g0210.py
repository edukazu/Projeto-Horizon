from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "g0210",
	varin= [],
	varout= [],
    )
    add_function(
	name= "EV_gimmick",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GM_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "GM_END",
	input_args  = [],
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
	name= "LP_propeller1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_propeller2",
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
	name= "camera_eye",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_set_calc_mode",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "get_timer",
	input_args  = [],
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
	name= "map_obj_set_animeclip_speed",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "sound_play_se_map_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_se_pitch",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_se",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "start_timer",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "stop_timer",
	input_args  = [],
	output_args = [],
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
#original file addr: 0x27e8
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
#original file addr: 0x27fa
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
#original file addr: 0x2810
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
#original file addr: 0x2826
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
#original file addr: 0x283c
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
#original file addr: 0x286b
    set_current_function("camera_eye")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_eye

    Command("Cmd_camera_01", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x289a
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
#original file addr: 0x28b5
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
#original file addr: 0x28ee
    set_current_function("sound_stop_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_se

    Command("Cmd_sound_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2909
    set_current_function("sound_set_se_pitch")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_se_pitch

    Command("Cmd_sound_18", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x292e
    set_current_function("start_timer")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

#Instructions start_timer

    Command("Cmd_system_1C", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x293b
    set_current_function("stop_timer")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

#Instructions stop_timer

    Command("Cmd_system_1D", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2948
    set_current_function("get_timer")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

#Instructions get_timer

    Command("Cmd_system_1F", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2951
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
#original file addr: 0x297b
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
#original file addr: 0x2996
    set_current_function("map_obj_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(93), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_animeclip_speed

    Command("Cmd_Auto_Fix_11_93", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x29b6
    set_current_function("camera_set_calc_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_set_calc_mode

    Command("Cmd_camera_0E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x29d1
    set_current_function("GM_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventBegin', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions GM_BEGIN

    CallFunctionFromAnotherScript("system", "OnGeneralEventBegin", [INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x29f5
    set_current_function("GM_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventEnd', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions GM_END

    CallFunctionFromAnotherScript("system", "OnGeneralEventEnd", [INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a19
    set_current_function("sound_play_se_map_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se_map_obj

    Command("Cmd_sound_1B", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a70
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a79
    set_current_function("Reinit")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunction("set_flag", [INT(150)])
    CallFunction("set_flag", [INT(151)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2aca
    set_current_function("OBJECT_setting")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['propeller1', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40900), UNDEF(0x0), 'propeller1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['propeller2', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40901), UNDEF(0x0), 'propeller2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_1', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_2', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_3', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_4', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_5', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_6', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_7', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_1_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_1_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_2_1', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_2_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_3_1', UNDEF(0x0), 'move_180', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_4_1', UNDEF(0x0), 'move_180', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_4_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_4_3', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_1', UNDEF(0x0), 'move_180_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_2', UNDEF(0x0), 'move_180', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_2', UNDEF(0x0), 'move_180_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_8', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_9', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_7_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_2', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_8', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_9', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_1', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_3', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_4', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_10_1', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_10_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['propeller1', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40900), UNDEF(0x0), 'propeller1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['propeller2', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40901), UNDEF(0x0), 'propeller2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_4_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_5_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_1', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_2', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_6_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_1', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_2', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_3', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_4', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_5', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_6', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage1_7_7', UNDEF(0x0), 'on_off_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_1_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_1_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_2_1', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_2_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_3_1', UNDEF(0x0), 'move_180', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_4_1', UNDEF(0x0), 'move_180', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_4_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_4_3', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_1', UNDEF(0x0), 'move_180_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_2', UNDEF(0x0), 'move_180', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_5_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_2', UNDEF(0x0), 'move_180_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_8', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_6_9', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_7_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_1', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_2', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_3', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_4', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_5', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_6', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_7', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_8', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_8_9', UNDEF(0x0), 'on_off_1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_1', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_3', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_9_4', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_10_1', UNDEF(0x0), 'move_90_2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_10_2', UNDEF(0x0), 'move_90', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_obj_play_animeclip", ['propeller1', 'anime', INT(0), INT(1), INT(0)])
    CallFunction("sound_play_se_map_obj", [INT(40900), 'propeller1', INT(0), INT(0), INT(0), '', INT(30), FLOAT(2.0), FLOAT(1.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['propeller2', 'anime', INT(0), INT(1), INT(0)])
    CallFunction("sound_play_se_map_obj", [INT(40901), 'propeller2', INT(0), INT(0), INT(0), '', INT(30), FLOAT(2.0), FLOAT(1.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_1', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_2', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_4_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_1', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_2', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_5_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_1', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_2', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_6_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_1', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_2', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_3', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_4', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_5', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_6', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage1_7_7', 'on_off_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_1_1', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_1_2', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_2_1', 'move_90_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_2_2', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_3_1', 'move_180', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_4_1', 'move_180', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_4_2', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_4_3', 'move_90_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_1', 'move_180_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_2', 'move_180', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_5_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_1', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_2', 'move_180_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_8', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_6_9', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_7_1', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_1', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_2', 'move_90_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_3', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_4', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_5', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_6', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_7', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_8', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_8_9', 'on_off_1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_9_1', 'move_90_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_9_2', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_9_3', 'move_90_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_9_4', 'move_90', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_10_1', 'move_90_2', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['stage3_10_2', 'move_90', INT(0), INT(1), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x37e7
    set_current_function("EV_gimmick")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['stage3_last', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40910), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40902), UNDEF(0x0), 'stage3_last', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(40), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

#Instructions EV_gimmick

    CallFunction("flag", [INT(152)])
    JumpWhenFalse("Loc_0", isfalse(LoadResult(0)))
    CallFunction("set_flag", [INT(152)])
    CallFunction("map_obj_play_animeclip", ['stage3_last', 'anime', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40910), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se_map_obj", [INT(40902), 'stage3_last', INT(0), INT(0), INT(0), '', INT(40), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])

    Label("Loc_0")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x38f1
    set_current_function("LP_propeller1")
    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.507999420166016), UNDEF(0x0), FLOAT(-7.594999313354492), UNDEF(0x0), FLOAT(46.85198974609375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.538000106811523), UNDEF(0x0), FLOAT(2.5059995651245117), UNDEF(0x0), FLOAT(46.66099548339844), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['SW_propeller1', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40900), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40910), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40900), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['propeller1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['propeller1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = ['COL_propeller1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['SW_propeller1', UNDEF(0x0), 'end', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

#Instructions LP_propeller1

    CallFunction("GM_BEGIN", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.507999420166016), FLOAT(-7.594999313354492), FLOAT(46.85198974609375), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.538000106811523), FLOAT(2.5059995651245117), FLOAT(46.66099548339844), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunction("map_obj_play_animeclip", ['SW_propeller1', 'anime', INT(0), INT(0), INT(0)])
    CallFunction("sound_stop_se", [INT(40900), INT(2)])
    CallFunction("sound_play_se", [INT(40910), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_se_pitch", [INT(40900), FLOAT(0.6999998092651367), INT(2), INT(2)])
    CallFunction("start_timer", [])

    Label("Loc_2")

    CallFunction("get_timer", [])
    JumpWhenFalse("Loc_1", lowerthan(LoadResult(0), FLOAT(2.0)))
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_5"))
    AssignVar("VAR_2", INT(0))
    AssignVar("VAR_3", FLOAT(1.0))
    CallFunction("get_timer", [])
    CallFunctionWithoutReturnAddr("map_obj_set_animeclip_speed", [TopVar("VAR_3"),TopVar("VAR_4"), 'propeller1', subtract(TopVar("VAR_3"), multiply(LoadResult(0), FLOAT(0.5)))])

    Label("Loc_5")

    CallFunction("wait", [INT(0)])
    JUMP('Loc_2')

    Label("Loc_1")

    CallFunction("map_obj_set_animeclip_speed", ['propeller1', FLOAT(0.0), INT(0)])
    CallFunction("stop_timer", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("map_obj_set_flag", ['COL_propeller1', INT(2048)])
    CallFunction("map_obj_play_animeclip", ['SW_propeller1', 'end', INT(0), INT(0), INT(0)])
    CallFunction("reset_flag", [INT(150)])
    CallFunction("GM_END", [])
    CallFunction("set_flag", [INT(10)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b99
    set_current_function("LP_propeller2")
    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.515998840332031), UNDEF(0x0), FLOAT(-21.227996826171875), UNDEF(0x0), FLOAT(46.63398742675781), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.511999130249023), UNDEF(0x0), FLOAT(-7.290998458862305), UNDEF(0x0), FLOAT(46.61698913574219), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['SW_propeller2', UNDEF(0x0), 'anime', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40901), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40910), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40901), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['propeller2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['propeller2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = ['COL_propeller2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['SW_propeller2', UNDEF(0x0), 'end', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

#Instructions LP_propeller2

    CallFunction("GM_BEGIN", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.515998840332031), FLOAT(-21.227996826171875), FLOAT(46.63398742675781), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.511999130249023), FLOAT(-7.290998458862305), FLOAT(46.61698913574219), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunction("map_obj_play_animeclip", ['SW_propeller2', 'anime', INT(0), INT(0), INT(0)])
    CallFunction("sound_stop_se", [INT(40901), INT(2)])
    CallFunction("sound_play_se", [INT(40910), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_se_pitch", [INT(40901), FLOAT(0.6999998092651367), INT(2), INT(2)])
    CallFunction("start_timer", [])

    Label("Loc_4")

    CallFunction("get_timer", [])
    JumpWhenFalse("Loc_3", lowerthan(LoadResult(0), FLOAT(2.0)))
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_6"))
    AssignVar("VAR_2", INT(0))
    AssignVar("VAR_3", FLOAT(1.0))
    CallFunction("get_timer", [])
    CallFunctionWithoutReturnAddr("map_obj_set_animeclip_speed", [TopVar("VAR_3"),TopVar("VAR_4"), 'propeller2', subtract(TopVar("VAR_3"), multiply(LoadResult(0), FLOAT(0.5)))])

    Label("Loc_6")

    CallFunction("wait", [INT(0)])
    JUMP('Loc_4')

    Label("Loc_3")

    CallFunction("map_obj_set_animeclip_speed", ['propeller2', FLOAT(0.0), INT(0)])
    CallFunction("stop_timer", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("map_obj_set_flag", ['COL_propeller2', INT(2048)])
    CallFunction("map_obj_play_animeclip", ['SW_propeller2', 'end', INT(0), INT(0), INT(0)])
    CallFunction("reset_flag", [INT(151)])
    CallFunction("GM_END", [])
    CallFunction("set_flag", [INT(10)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()