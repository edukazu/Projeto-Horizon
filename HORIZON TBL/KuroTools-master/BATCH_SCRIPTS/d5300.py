from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5300",
	varin= [],
	varout= [],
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
	name= "EVENT_END_BTL",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', INT(0), INT(0)],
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
	name= "EnterNextMap",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_POM_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_POM_03_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_POM_03_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_POM_03_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_TBOX_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_TBOX_03_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_TBOX_03_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_TBOX_03_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "STOPPER_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "STOPPER_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ShowDoor",
	input_args  = [],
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
	name= "btl_start",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "camera_lookat_chr2",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_pop_status",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "effect_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_play",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-2), INT(0), FLOAT(0.0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_release",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_transform",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "event_set_que",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "game_get_free_dungeon_entry_check",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_open_free_dungeon_menu",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_set_fdungeon_block_clear",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "goal_lp_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "goal_lp_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "goal_lp_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "goal_lp_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "goal_lp_04",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "map_effect_set_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_entry_jump",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "map_load_mons_table",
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

    add_function(
	name= "map_set_lookpoint_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "reset_flag_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x246c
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
#original file addr: 0x247e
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
#original file addr: 0x2494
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
#original file addr: 0x24aa
    set_current_function("reset_flag_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag_range

    Command("Cmd_system_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24c5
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
#original file addr: 0x24ef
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
#original file addr: 0x2514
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
#original file addr: 0x2539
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
#original file addr: 0x2554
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
#original file addr: 0x2579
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
#original file addr: 0x259e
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
#original file addr: 0x25b4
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
#original file addr: 0x25ca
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
#original file addr: 0x25d7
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
#original file addr: 0x25ed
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
#original file addr: 0x2608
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
#original file addr: 0x2623
    set_current_function("map_entry_jump")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_entry_jump

    Command("Cmd_map_2C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2639
    set_current_function("map_set_lookpoint_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_lookpoint_enable

    Command("Cmd_map_48", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2654
    set_current_function("map_effect_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(78), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_effect_set_enable

    Command("Cmd_map_4E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x266f
    set_current_function("chr_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create

    Command("Cmd_characters_1C", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2694
    set_current_function("chr_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_release

    Command("Cmd_characters_1D", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26aa
    set_current_function("camera_lookat_chr2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr2

    Command("Cmd_camera_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26e3
    set_current_function("camera_rotate_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate_chr

    Command("Cmd_camera_11", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2717
    set_current_function("camera_pop_status")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_pop_status

    Command("Cmd_camera_19", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2737
    set_current_function("btl_start")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_start

    Command("Cmd_btl_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2757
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
#original file addr: 0x2776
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
#original file addr: 0x279d
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_END_BTL

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunction("btl_start", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    CallFunctionFromAnotherScript("system", "OnEventEndBattleStart", [])
    CallFunction("event_set_que", [LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27fe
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
#original file addr: 0x2816
    set_current_function("STOPPER_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnStopperBegin', UNDEF(0x0)],
    )

#Instructions STOPPER_BEGIN

    CallFunctionFromAnotherScript("system", "OnStopperBegin", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x282e
    set_current_function("STOPPER_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnStopperEnd', UNDEF(0x0)],
    )

#Instructions STOPPER_END

    CallFunctionFromAnotherScript("system", "OnStopperEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2846
    set_current_function("event_set_que")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_set_que

    Command("Cmd_event_28", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2861
    set_current_function("effect_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_load

    Command("Cmd_unknown_5_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2886
    set_current_function("effect_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_release

    Command("Cmd_unknown_5_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28a6
    set_current_function("effect_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_play

    Command("Cmd_unknown_5_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28d5
    set_current_function("effect_set_transform")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform

    Command("Cmd_unknown_5_04", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x291d
    set_current_function("effect_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_alpha

    Command("Cmd_unknown_5_14", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2947
    set_current_function("game_open_free_dungeon_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_open_free_dungeon_menu

    Command("Cmd_achievements_06", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2962
    set_current_function("game_get_free_dungeon_entry_check")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_get_free_dungeon_entry_check

    Command("Cmd_achievements_18", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2979
    set_current_function("game_set_fdungeon_block_clear")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

#Instructions game_set_fdungeon_block_clear

    Command("Cmd_achievements_27", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2986
    set_current_function("Init")
    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_0', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(601), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_1', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(602), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_2', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(603), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_3', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(604), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_4', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(605), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_5', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(606), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_6', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(607), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_7', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(608), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_8', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(609), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_9', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5300_0', UNDEF(0x0)],
    )

#Instructions Init

    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_0'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("flag", [INT(601)])
    JumpWhenFalse("Loc_2", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_1'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ｂ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_2")

    CallFunction("flag", [INT(602)])
    JumpWhenFalse("Loc_3", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_2'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ｃ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_3")

    CallFunction("flag", [INT(603)])
    JumpWhenFalse("Loc_4", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_3'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_4")

    CallFunction("flag", [INT(604)])
    JumpWhenFalse("Loc_5", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_4'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ｂ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_5")

    CallFunction("flag", [INT(605)])
    JumpWhenFalse("Loc_6", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_5'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ｃ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_6")

    CallFunction("flag", [INT(606)])
    JumpWhenFalse("Loc_7", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_6'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ｃ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_7")

    CallFunction("flag", [INT(607)])
    JumpWhenFalse("Loc_8", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_7'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ｃ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_8")

    CallFunction("flag", [INT(608)])
    JumpWhenFalse("Loc_9", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_8'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ｃ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_9")

    CallFunction("flag", [INT(609)])
    JumpWhenFalse("Loc_10", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5300_9'])
    AssignVar("VAR_0", 'Floor２\u3000エネミーセット：\u3000Ｃ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_10")

    CallFunction("map_load_mons_table", ['t_mon_d5300_0'])
    AssignVar("VAR_0", 'XXXXXXX\u3000エネミーセット：\u3000選出エラー')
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
#original file addr: 0x2c7e
    set_current_function("Reinit")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_00', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_00', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_03', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(621), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(685), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(686), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(687), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(688), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = ['goal_lp_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(689), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(650), UNDEF(0x0), INT(675), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(650), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(671), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(655), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(651), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['d5300_gate_00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['d5300_gate_01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['d5300_gate_02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['d5300_gate_03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['Treasure09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['d5300_gate_04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(621), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.FdungeonStartVoicePlay', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunction("map_event_box_set_enable", ['entry_0', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_00', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_00', INT(0)])
    CallFunction("map_event_box_set_enable", ['entry_1', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_01', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_01', INT(0)])
    CallFunction("map_event_box_set_enable", ['entry_2', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_02', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_02', INT(0)])
    CallFunction("map_event_box_set_enable", ['entry_3', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_03', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_03', INT(0)])
    CallFunction("map_event_box_set_enable", ['entry_4', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_04', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_04', INT(0)])
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("game_get_free_dungeon_entry_check", ['entry_0', INT(0)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", 'スタート地点：\u3000０\u3000')
    POP2(1)
    JUMP('Loc_12')

    Label("Loc_11")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_1', INT(0)])
    JumpWhenFalse("Loc_13", LoadResult(0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", 'スタート地点：\u3000１\u3000')
    POP2(1)
    JUMP('Loc_12')

    Label("Loc_13")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_2', INT(0)])
    JumpWhenFalse("Loc_14", LoadResult(0))
    AssignVar("VAR_1", INT(2))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", 'スタート地点：\u3000２\u3000')
    POP2(1)
    JUMP('Loc_12')

    Label("Loc_14")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_3', INT(0)])
    JumpWhenFalse("Loc_15", LoadResult(0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", 'スタート地点：\u3000３\u3000')
    POP2(1)
    JUMP('Loc_12')

    Label("Loc_15")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_4', INT(0)])
    JumpWhenFalse("Loc_16", LoadResult(0))
    AssignVar("VAR_1", INT(4))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", 'スタート地点：\u3000４\u3000')
    POP2(1)
    JUMP('Loc_12')

    Label("Loc_16")

    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", 'スタート地点：エラー')
    POP2(1)

    Label("Loc_12")

    AssignVar("VAR_1", '----------------------------')
    POP2(1)
    AssignVar("VAR_1", '----------------------------')
    POP2(1)
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(-1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("game_get_free_dungeon_entry_check", ['entry_0', INT(1)])
    JumpWhenFalse("Loc_17", LoadResult(0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", 'ゴール地点：\u3000０\u3000')
    POP2(1)
    JUMP('Loc_18')

    Label("Loc_17")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_1', INT(1)])
    JumpWhenFalse("Loc_19", LoadResult(0))
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", 'ゴール地点：\u3000１\u3000')
    POP2(1)
    JUMP('Loc_18')

    Label("Loc_19")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_2', INT(1)])
    JumpWhenFalse("Loc_20", LoadResult(0))
    AssignVar("VAR_2", INT(2))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", 'ゴール地点：\u3000２\u3000')
    POP2(1)
    JUMP('Loc_18')

    Label("Loc_20")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_3', INT(1)])
    JumpWhenFalse("Loc_21", LoadResult(0))
    AssignVar("VAR_2", INT(3))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", 'ゴール地点：\u3000３\u3000')
    POP2(1)
    JUMP('Loc_18')

    Label("Loc_21")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_4', INT(1)])
    JumpWhenFalse("Loc_22", LoadResult(0))
    AssignVar("VAR_2", INT(4))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", 'ゴール地点：\u3000４\u3000')
    POP2(1)
    JUMP('Loc_18')

    Label("Loc_22")

    AssignVar("VAR_2", INT(-1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", 'ゴール地点：エラー')
    POP2(1)

    Label("Loc_18")

    AssignVar("VAR_2", '----------------------------')
    POP2(1)
    CallFunction("flag", [INT(621)])
    JumpWhenFalse("Loc_23", LoadResult(0))
    JumpWhenFalse("Loc_24", equal(LoadVar("VAR_1"), INT(0)))
    CallFunction("map_event_box_set_enable", ['entry_0', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_00', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_00', INT(1)])
    CallFunction("set_flag", [INT(685)])
    JUMP('Loc_23')

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("VAR_1"), INT(1)))
    CallFunction("map_event_box_set_enable", ['entry_1', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_01', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_01', INT(1)])
    CallFunction("set_flag", [INT(686)])
    JUMP('Loc_23')

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("VAR_1"), INT(2)))
    CallFunction("map_event_box_set_enable", ['entry_2', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_02', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_02', INT(1)])
    CallFunction("set_flag", [INT(687)])
    JUMP('Loc_23')

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_1"), INT(3)))
    CallFunction("map_event_box_set_enable", ['entry_3', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_03', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_03', INT(1)])
    CallFunction("set_flag", [INT(688)])
    JUMP('Loc_23')

    Label("Loc_27")

    JumpWhenFalse("Loc_23", equal(LoadVar("VAR_1"), INT(4)))
    CallFunction("map_event_box_set_enable", ['entry_4', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_04', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['goal_lp_04', INT(1)])
    CallFunction("set_flag", [INT(689)])

    Label("Loc_23")

    CallFunction("reset_flag_range", [INT(650), INT(675)])
    JumpWhenFalse("Loc_28", equal(LoadVar("VAR_0"), INT(0)))
    JUMP('Loc_29')

    Label("Loc_28")

    JumpWhenFalse("Loc_30", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("set_flag", [INT(650)])
    JUMP('Loc_29')

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("set_flag", [INT(671)])
    JUMP('Loc_29')

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("set_flag", [INT(655)])
    JUMP('Loc_29')

    Label("Loc_32")

    JumpWhenFalse("Loc_29", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("set_flag", [INT(651)])

    Label("Loc_29")

    JumpWhenFalse("Loc_33", or2(greateroreq(LoadVar("VAR_0"), INT(0)), greateroreq(LoadVar("VAR_1"), INT(0))))
    JumpWhenFalse("Loc_34", or3(equal(LoadVar("VAR_0"), INT(0)), equal(LoadVar("VAR_1"), INT(0))))
    CallFunction("map_obj_set_flag", ['Treasure00', INT(2048)])
    CallFunction("map_obj_set_flag", ['Treasure01', INT(2048)])
    JUMP('Loc_35')

    Label("Loc_34")

    CallFunction("map_obj_set_flag", ['d5300_gate_00', INT(2048)])

    Label("Loc_35")

    JumpWhenFalse("Loc_36", or3(equal(LoadVar("VAR_0"), INT(1)), equal(LoadVar("VAR_1"), INT(1))))
    CallFunction("map_obj_set_flag", ['Treasure02', INT(2048)])
    CallFunction("map_obj_set_flag", ['Treasure03', INT(2048)])
    JUMP('Loc_37')

    Label("Loc_36")

    CallFunction("map_obj_set_flag", ['d5300_gate_01', INT(2048)])

    Label("Loc_37")

    JumpWhenFalse("Loc_38", or3(equal(LoadVar("VAR_0"), INT(2)), equal(LoadVar("VAR_1"), INT(2))))
    CallFunction("map_obj_set_flag", ['Treasure04', INT(2048)])
    CallFunction("map_obj_set_flag", ['Treasure05', INT(2048)])
    JUMP('Loc_39')

    Label("Loc_38")

    CallFunction("map_obj_set_flag", ['d5300_gate_02', INT(2048)])

    Label("Loc_39")

    JumpWhenFalse("Loc_40", or3(equal(LoadVar("VAR_0"), INT(3)), equal(LoadVar("VAR_1"), INT(3))))
    CallFunction("map_obj_set_flag", ['Treasure06', INT(2048)])
    CallFunction("map_obj_set_flag", ['Treasure07', INT(2048)])
    JUMP('Loc_41')

    Label("Loc_40")

    CallFunction("map_obj_set_flag", ['d5300_gate_03', INT(2048)])

    Label("Loc_41")

    JumpWhenFalse("Loc_42", or3(equal(LoadVar("VAR_0"), INT(4)), equal(LoadVar("VAR_1"), INT(4))))
    CallFunction("map_obj_set_flag", ['Treasure08', INT(2048)])
    CallFunction("map_obj_set_flag", ['Treasure09', INT(2048)])
    JUMP('Loc_33')

    Label("Loc_42")

    CallFunction("map_obj_set_flag", ['d5300_gate_04', INT(2048)])

    Label("Loc_33")

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_43", LoadResult(0))

    Label("Loc_43")

    CallFunction("flag", [INT(621)])
    JumpWhenFalse("Loc_44", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_44", LoadResult(0))
    CallFunctionFromAnotherScript("system", "FdungeonStartVoicePlay", [])

    Label("Loc_44")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x36fa
    set_current_function("ShowDoor")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr8999', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'map/d0100_00b', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(-26.5), UNDEF(0x0), FLOAT(361.5), UNDEF(0x0), FLOAT(160.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(-26.5), UNDEF(0x0), FLOAT(361.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-55.0), UNDEF(0x0), FLOAT(-34.5), UNDEF(0x0), FLOAT(213.0), UNDEF(0x0), FLOAT(210.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(-55.0), UNDEF(0x0), FLOAT(-34.5), UNDEF(0x0), FLOAT(213.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(66.0), UNDEF(0x0), FLOAT(-30.495994567871094), UNDEF(0x0), FLOAT(132.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(66.0), UNDEF(0x0), FLOAT(-30.495994567871094), UNDEF(0x0), FLOAT(132.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-19.040000915527344), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(210.61199951171875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(-19.040000915527344), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(210.61199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(150.76397705078125), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(162.30596923828125), UNDEF(0x0), FLOAT(-90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(150.76397705078125), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(162.30596923828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.39399993419647217), UNDEF(0x0), FLOAT(1.3849997520446777), UNDEF(0x0), FLOAT(-0.4239999055862427), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(26.445999145507812), UNDEF(0x0), FLOAT(220.844970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.354999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.5), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.ShowDoor_SE', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_0', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['entry_4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_gate_eff_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

#Instructions ShowDoor

    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40000), 'chr8999', '', or1(INT(2), INT(8))])
    CallFunction("effect_load", [INT(65535), INT(3001), 'map/d0100_00b', INT(0)])
    CallFunction("end_async", [])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), INT(0), INT(0)])
    CallFunction("game_get_free_dungeon_entry_check", ['entry_0', INT(1)])
    JumpWhenFalse("Loc_45", LoadResult(0))
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-8.0), FLOAT(-26.5), FLOAT(361.5), FLOAT(160.0)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(-8.0), FLOAT(-26.5), FLOAT(361.5), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    JUMP('Loc_46')

    Label("Loc_45")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_1', INT(1)])
    JumpWhenFalse("Loc_47", LoadResult(0))
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-55.0), FLOAT(-34.5), FLOAT(213.0), FLOAT(210.0)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(-55.0), FLOAT(-34.5), FLOAT(213.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    JUMP('Loc_46')

    Label("Loc_47")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_2', INT(1)])
    JumpWhenFalse("Loc_48", LoadResult(0))
    CallFunction("chr_set_pos", [INT(40000), FLOAT(66.0), FLOAT(-30.495994567871094), FLOAT(132.0), FLOAT(90.0)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(66.0), FLOAT(-30.495994567871094), FLOAT(132.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    JUMP('Loc_46')

    Label("Loc_48")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_3', INT(1)])
    JumpWhenFalse("Loc_49", LoadResult(0))
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-19.040000915527344), FLOAT(-32.0), FLOAT(210.61199951171875), FLOAT(90.0)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(-19.040000915527344), FLOAT(-32.0), FLOAT(210.61199951171875), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    JUMP('Loc_46')

    Label("Loc_49")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_4', INT(1)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    CallFunction("chr_set_pos", [INT(40000), FLOAT(150.76397705078125), FLOAT(-32.0), FLOAT(162.30596923828125), FLOAT(-90.0)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), FLOAT(150.76397705078125), FLOAT(-32.0), FLOAT(162.30596923828125), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])

    Label("Loc_46")

    CallFunction("camera_lookat_chr2", [INT(40000), '', FLOAT(-0.39399993419647217), FLOAT(1.3849997520446777), FLOAT(-0.4239999055862427), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40000), FLOAT(26.445999145507812), FLOAT(220.844970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.354999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.5), INT(2), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(1.0), INT(0)])
    CallFunctionFromAnotherScript("sound", "ShowDoor_SE", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    CallFunction("camera_pop_status", [INT(65535), FLOAT(0.0), INT(3)])
    CallFunction("chr_release", [INT(40000)])
    CallFunction("effect_release", [INT(65535), INT(3001), INT(0)])
    CallFunction("game_get_free_dungeon_entry_check", ['entry_0', INT(1)])
    JumpWhenFalse("Loc_50", LoadResult(0))
    CallFunction("map_event_box_set_enable", ['entry_0', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_00', INT(1)])
    JUMP('Loc_51')

    Label("Loc_50")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_1', INT(1)])
    JumpWhenFalse("Loc_52", LoadResult(0))
    CallFunction("map_event_box_set_enable", ['entry_1', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_01', INT(1)])
    JUMP('Loc_51')

    Label("Loc_52")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_2', INT(1)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    CallFunction("map_event_box_set_enable", ['entry_2', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_02', INT(1)])
    JUMP('Loc_51')

    Label("Loc_53")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_3', INT(1)])
    JumpWhenFalse("Loc_54", LoadResult(0))
    CallFunction("map_event_box_set_enable", ['entry_3', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_03', INT(1)])
    JUMP('Loc_51')

    Label("Loc_54")

    CallFunction("game_get_free_dungeon_entry_check", ['entry_4', INT(1)])
    JumpWhenFalse("Loc_51", LoadResult(0))
    CallFunction("map_event_box_set_enable", ['entry_4', INT(0)])
    CallFunction("map_effect_set_enable", ['EV_gate_eff_04', INT(1)])

    Label("Loc_51")

    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_wait", [INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3f7c
    set_current_function("goal_lp_00")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sys_event.FreeDungeonRuleClearLP', UNDEF(0x0)],
    )

#Instructions goal_lp_00

    CallFunctionFromAnotherScript("sys_event", "FreeDungeonRuleClearLP", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3f94
    set_current_function("goal_lp_01")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sys_event.FreeDungeonRuleClearLP', UNDEF(0x0)],
    )

#Instructions goal_lp_01

    CallFunctionFromAnotherScript("sys_event", "FreeDungeonRuleClearLP", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3fac
    set_current_function("goal_lp_02")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sys_event.FreeDungeonRuleClearLP', UNDEF(0x0)],
    )

#Instructions goal_lp_02

    CallFunctionFromAnotherScript("sys_event", "FreeDungeonRuleClearLP", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3fc4
    set_current_function("goal_lp_03")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sys_event.FreeDungeonRuleClearLP', UNDEF(0x0)],
    )

#Instructions goal_lp_03

    CallFunctionFromAnotherScript("sys_event", "FreeDungeonRuleClearLP", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3fdc
    set_current_function("goal_lp_04")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sys_event.FreeDungeonRuleClearLP', UNDEF(0x0)],
    )

#Instructions goal_lp_04

    CallFunctionFromAnotherScript("sys_event", "FreeDungeonRuleClearLP", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3ff4
    set_current_function("EnterNextMap")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EnterNextMap

    CallFunction("STOPPER_BEGIN", [])
    CallFunction("map_entry_jump", [LoadVar("PARAM_0")])
    CallFunction("game_open_free_dungeon_menu", [INT(2), INT(0)])
    CallFunction("STOPPER_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x404c
    set_current_function("FD_BTL_TBOX_03_00")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6026), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_TBOX_03_00

    CallFunction("EVENT_BEGIN", [INT(6026)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4079
    set_current_function("FD_BTL_TBOX_03_00_END")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['area_tbox', UNDEF(0x0)],
    )

#Instructions FD_BTL_TBOX_03_00_END

    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("EVENT_END_BTL", ['area_tbox', '', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x40d0
    set_current_function("FD_BTL_TBOX_03_01")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6027), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_TBOX_03_01

    CallFunction("EVENT_BEGIN", [INT(6027)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x40fd
    set_current_function("FD_BTL_TBOX_03_01_END")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

#Instructions FD_BTL_TBOX_03_01_END

    CallFunction("game_set_fdungeon_block_clear", [])
    CallFunction("EVENT_END", [])
    CallFunction("game_open_free_dungeon_menu", [INT(6), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x413f
    set_current_function("FD_BTL_POM_03_00")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6046), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_POM_03_00

    CallFunction("EVENT_BEGIN", [INT(6046)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x416c
    set_current_function("FD_BTL_POM_03_00_END")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['area_pom', UNDEF(0x0)],
    )

#Instructions FD_BTL_POM_03_00_END

    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("EVENT_END_BTL", ['area_pom', '', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41c3
    set_current_function("FD_BTL_POM_03_01")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6047), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_POM_03_01

    CallFunction("EVENT_BEGIN", [INT(6047)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41f0
    set_current_function("FD_BTL_POM_03_01_END")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

#Instructions FD_BTL_POM_03_01_END

    CallFunction("game_set_fdungeon_block_clear", [])
    CallFunction("EVENT_END", [])
    CallFunction("game_open_free_dungeon_menu", [INT(2), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()