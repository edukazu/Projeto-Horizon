from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1005",
	varin= [],
	varout= [],
    )
    add_function(
	name= "ChrBigMonitor",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ChrMonitor",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ChrMonitorTest",
	input_args  = [UNDEF(0x9), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(40023), 'chr5123', 'AniLiveWait', INT(0), INT(1), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ChrMonitor_Red",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EFactorEffects",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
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
	name= "Init",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MovieTest",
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
	name= "SwordTowerEnd",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TALK_BEGIN",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(4.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TALK_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TK_Test",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TransitionARTest",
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
	name= "camera_lookat_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_attach_clone_and_attach",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_face",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_get_monitor_offscreen_id",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_register_monitor_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_flag",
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
	name= "chr_set_dynamic_bone_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(0)],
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
	name= "chr_set_monitor",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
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
	name= "effect_set_hsv",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "event_get_mode",
	input_args  = [],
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
	name= "map_load_mons_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_movie",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_additem",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_close",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_create",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(32)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_is_canceled",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_open",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(1), ''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "movie_play",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_clear",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_transition_ar",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_zoc_filter_set_intensity",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_zoc_filter_set_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_zoc_filter_set_radius_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
#original file addr: 0x7b38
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
#original file addr: 0x7b4e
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
#original file addr: 0x7b78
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
#original file addr: 0x7b93
    set_current_function("chr_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_flag

    Command("Cmd_characters_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bae
    set_current_function("chr_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_play_animeclip

    Command("Cmd_characters_17", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bd8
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
#original file addr: 0x7bfd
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
#original file addr: 0x7c22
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
#original file addr: 0x7c3d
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
#original file addr: 0x7c62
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
#original file addr: 0x7c87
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
#original file addr: 0x7c9d
    set_current_function("movie_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions movie_play

    Command("Cmd_movies_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7cbd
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
#original file addr: 0x7cd3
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
#original file addr: 0x7ce0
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
#original file addr: 0x7cf6
    set_current_function("map_obj_set_movie")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(46), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_movie

    Command("Cmd_map_2E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d20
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
#original file addr: 0x7d45
    set_current_function("chr_attach_clone_and_attach")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(207), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_clone_and_attach

    Command("Cmd_characters_CF", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d6b
    set_current_function("chr_face")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_face

    Command("Cmd_characters_5E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d86
    set_current_function("chr_set_dynamic_bone_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(95), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_influence

    Command("Cmd_characters_5F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7db0
    set_current_function("chr_set_talk_event")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_talk_event

    Command("Cmd_characters_6C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7dcb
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
#original file addr: 0x7de6
    set_current_function("chr_set_monitor")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(216), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_monitor

    Command("Cmd_Auto_Fix_1_216", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e10
    set_current_function("chr_get_monitor_offscreen_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(218), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_get_monitor_offscreen_id

    Command("Cmd_Auto_Fix_1_218", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e27
    set_current_function("chr_register_monitor_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_register_monitor_chr

    Command("Cmd_Auto_Fix_1_219", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e47
    set_current_function("party_clear")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_clear

    Command("Cmd_party_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e5d
    set_current_function("party_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_join

    Command("Cmd_party_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e7d
    set_current_function("camera_lookat_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr

    Command("Cmd_camera_0F", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7eb6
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
#original file addr: 0x7eef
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
#original file addr: 0x7f23
    set_current_function("TALK_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TALK_BEGIN

    CallFunctionFromAnotherScript("system", "OnTalkBegin", [LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f4d
    set_current_function("TALK_END")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEndCam', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEnd', UNDEF(0x0)],
    )

#Instructions TALK_END

    CallFunction("event_get_mode", [])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(3)))
    CallFunctionFromAnotherScript("system", "OnTalkEndCam", [])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunctionFromAnotherScript("system", "OnTalkEnd", [])

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f96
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
#original file addr: 0x7fb5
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
#original file addr: 0x7fdc
    set_current_function("event_get_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

#Instructions event_get_mode

    Command("Cmd_event_19", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7fe5
    set_current_function("menu_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_create

    Command("Cmd_menu_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x800a
    set_current_function("menu_additem")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_additem

    Command("AddItemToMenu", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x802a
    set_current_function("menu_open")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_open

    Command("OpenMenu", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8054
    set_current_function("menu_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_close

    Command("CloseMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x806a
    set_current_function("menu_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_wait

    Command("Cmd_menu_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x807c
    set_current_function("menu_is_canceled")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_is_canceled

    Command("Cmd_menu_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x808e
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
#original file addr: 0x80b3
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
#original file addr: 0x80d3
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
#original file addr: 0x8102
    set_current_function("effect_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_chr

    Command("Cmd_unknown_5_07", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8159
    set_current_function("effect_set_hsv")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_hsv

    Command("Cmd_unknown_5_16", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x818d
    set_current_function("effect_set_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_speed

    Command("Cmd_unknown_5_1E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x81b7
    set_current_function("screen_dof_set_focus_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_range

    Command("Cmd_unknown_8_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x81dc
    set_current_function("screen_transition_ar")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_transition_ar

    Command("Cmd_Auto_Fix_19_27", [LoadVar("PARAM_21"), LoadVar("PARAM_20"), LoadVar("PARAM_19"), LoadVar("PARAM_18"), LoadVar("PARAM_17"), LoadVar("PARAM_16"), LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_22", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x825b
    set_current_function("screen_zoc_filter_set_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_zoc_filter_set_param

    Command("Cmd_Auto_Fix_19_28", [LoadVar("PARAM_22"), LoadVar("PARAM_21"), LoadVar("PARAM_20"), LoadVar("PARAM_19"), LoadVar("PARAM_18"), LoadVar("PARAM_17"), LoadVar("PARAM_16"), LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_23", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82df
    set_current_function("screen_zoc_filter_set_intensity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_zoc_filter_set_intensity

    Command("Cmd_Auto_Fix_19_29", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82ff
    set_current_function("screen_zoc_filter_set_radius_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_zoc_filter_set_radius_ratio

    Command("Cmd_Auto_Fix_19_30", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x831f
    set_current_function("Init")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1005', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_join", [INT(6), INT(-1), INT(0)])
    CallFunction("map_load_mons_table", ['t_mon_a1005'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8394
    set_current_function("Reinit")
    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.06399998068809509), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.947999954223633), UNDEF(0x0), FLOAT(1.745999813079834), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'Mr. Test.', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.925998687744141), UNDEF(0x0), FLOAT(183.1529541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'a1005.TK_Test', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr0127', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'rob0012', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40004), UNDEF(0x0), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40004), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'rob0012', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40019), UNDEF(0x0), INT(2), UNDEF(0x0), 'UlricaMonitorOn_Mekakushi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), 'rob0012', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40015), UNDEF(0x0), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40015), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40015), UNDEF(0x0), INT(2), UNDEF(0x0), 'TestMonitorEffectMekakushi_A', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), 'rob0012', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40016), UNDEF(0x0), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40016), UNDEF(0x0), INT(2), UNDEF(0x0), 'TestMonitorEffectMekakushi_B', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), 'rob0012', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40017), UNDEF(0x0), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40017), UNDEF(0x0), INT(2), UNDEF(0x0), 'TestMonitorEffectMekakushi_C', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), 'rob0012', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40018), UNDEF(0x0), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40018), UNDEF(0x0), INT(2), UNDEF(0x0), 'TestMonitorEffectMekakushi_D', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr0010_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'battle', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), 'chr0009', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), FLOAT(5.799999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40033), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40033), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniBtlAuraEffSt', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), 'chr0010', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), FLOAT(8.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40034), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40034), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniShinsyokuEffects', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), 'chr5123', UNDEF(0x0), 'AniLiveWait', UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), INT(40029), UNDEF(0x0), 'chr0336', UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-4), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), INT(40030), UNDEF(0x0), 'chr0336', UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-6), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), INT(40031), UNDEF(0x0), 'chr0119', UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-14), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'a1005です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.06399998068809509), FLOAT(0.0), FLOAT(-5.947999954223633), FLOAT(1.745999813079834)])
    CallFunction("camera_lookat_chr", [INT(65533), '', INT(0), FLOAT(1.5), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_create", [INT(40022), 'chr9990', '', INT(0)])
    CallFunction("chr_set_display_name", [INT(40022), 'Sr. Teste.'])
    CallFunction("chr_set_pos", [INT(40022), FLOAT(-1.0), FLOAT(0.0), FLOAT(6.925998687744141), FLOAT(183.1529541015625)])
    CallFunction("chr_set_talk_event", [INT(40022), 'a1005.TK_Test'])
    CallFunction("chr_create", [INT(40003), 'chr0127', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40003), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40003), INT(4), FLOAT(0.0), INT(2), INT(180)])
    Command("SetAnimation", [INT(40003), INT(2), 'AniBtlArmed'])
    CallFunction("chr_create", [INT(40004), 'rob0012', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40004), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40004), INT(0), FLOAT(-0.5), INT(0), INT(180)])
    Command("SetAnimation", [INT(40004), INT(2), 'UlricaMonitorOn'])
    Command("SetAnimation", [INT(40004), INT(2), 'AniWait2'])
    CallFunction("chr_create", [INT(40019), 'rob0012', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40019), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40019), FLOAT(1.5), FLOAT(-0.5), INT(0), INT(180)])
    Command("SetAnimation", [INT(40019), INT(2), 'UlricaMonitorOn_Mekakushi'])
    Command("SetAnimation", [INT(40019), INT(2), 'AniWait2'])
    CallFunction("chr_create", [INT(40015), 'rob0012', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40015), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40015), INT(0), FLOAT(-0.5), FLOAT(2.0), INT(180)])
    Command("SetAnimation", [INT(40015), INT(2), 'UlricaMonitorOn'])
    Command("SetAnimation", [INT(40015), INT(2), 'AniWait2'])
    Command("SetAnimation", [INT(40015), INT(2), 'TestMonitorEffectMekakushi_A'])
    CallFunction("chr_create", [INT(40016), 'rob0012', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40016), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40016), INT(0), FLOAT(-0.5), FLOAT(4.0), INT(180)])
    Command("SetAnimation", [INT(40016), INT(2), 'UlricaMonitorOn'])
    Command("SetAnimation", [INT(40016), INT(2), 'AniWait2'])
    Command("SetAnimation", [INT(40016), INT(2), 'TestMonitorEffectMekakushi_B'])
    CallFunction("chr_create", [INT(40017), 'rob0012', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40017), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40017), INT(0), FLOAT(-0.5), FLOAT(6.0), INT(180)])
    Command("SetAnimation", [INT(40017), INT(2), 'UlricaMonitorOn'])
    Command("SetAnimation", [INT(40017), INT(2), 'AniWait2'])
    Command("SetAnimation", [INT(40017), INT(2), 'TestMonitorEffectMekakushi_C'])
    CallFunction("chr_create", [INT(40018), 'rob0012', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40018), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40018), INT(0), FLOAT(-0.5), FLOAT(8.0), INT(180)])
    Command("SetAnimation", [INT(40018), INT(2), 'UlricaMonitorOn'])
    Command("SetAnimation", [INT(40018), INT(2), 'AniWait2'])
    Command("SetAnimation", [INT(40018), INT(2), 'TestMonitorEffectMekakushi_D'])
    CallFunction("chr_create", [INT(40005), 'chr0010_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40005), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40005), FLOAT(3.799999237060547), FLOAT(0.0), INT(0), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40005), 'battle', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40033), 'chr0009', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40033), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40033), FLOAT(5.799999237060547), FLOAT(0.0), INT(0), INT(180)])
    Command("SetAnimation", [INT(40033), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40033), INT(3), 'AniBtlAuraEffSt', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40034), 'chr0010', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40034), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40034), FLOAT(8.5), FLOAT(0.0), INT(0), INT(180)])
    Command("SetAnimation", [INT(40034), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40034), INT(3), 'AniShinsyokuEffects', FLOAT(0.0)])
    CallFunction("EFactorEffects", [])
    CallFunction("ChrMonitorTest", [INT(40023), 'chr5123', 'AniLiveWait', INT(-2), FLOAT(1.5), INT(0), INT(180)])
    CallFunction("ChrMonitor", [INT(40024), INT(40029), 'chr0336', 'AniWait', INT(-4), FLOAT(1.5), INT(0), INT(180)])
    CallFunction("ChrMonitor_Red", [INT(40025), INT(40030), 'chr0336', 'AniWait', INT(-6), FLOAT(1.5), INT(0), INT(180)])
    CallFunction("ChrBigMonitor", [INT(40026), INT(40031), 'chr0119', 'AniWait', INT(-14), FLOAT(3.5), INT(0), INT(180)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c88
    set_current_function("SwordTowerEnd")
    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(15.731998443603516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-24.360000610351562), UNDEF(0x0), FLOAT(271.697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'cut5_anim', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(13), UNDEF(0x0), INT(1000), UNDEF(0x0), 'inner_yari', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(14), UNDEF(0x0), INT(1000), UNDEF(0x0), 'outer_yari', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(14), UNDEF(0x0), INT(1000), UNDEF(0x0), 'outer_yarigrd', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(13), UNDEF(0x0), INT(1000), UNDEF(0x0), 'jimen_yariB', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(13), UNDEF(0x0), INT(1000), UNDEF(0x0), 'jimen_yariE', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(14), UNDEF(0x0), INT(1000), UNDEF(0x0), 'jimen_yariA', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(14), UNDEF(0x0), INT(1000), UNDEF(0x0), 'jimen_yariC', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), INT(14), UNDEF(0x0), INT(1000), UNDEF(0x0), 'jimen_yariD', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

#Instructions SwordTowerEnd

    CallFunction("chr_reset_flag", [INT(59903), INT(2)])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(15.731998443603516), FLOAT(0.0), FLOAT(-24.360000610351562), FLOAT(271.697998046875)])
    CallFunction("chr_play_animeclip", [INT(59903), 'cut5_anim', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(13), INT(1000), 'inner_yari', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(14), INT(1000), 'outer_yari', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(14), INT(1000), 'outer_yarigrd', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(13), INT(1000), 'jimen_yariB', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(13), INT(1000), 'jimen_yariE', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(14), INT(1000), 'jimen_yariA', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(14), INT(1000), 'jimen_yariC', 'hold'])
    CallFunction("chr_attach_clone_and_attach", [INT(59903), INT(14), INT(1000), 'jimen_yariD', 'hold'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e6e
    set_current_function("TK_Test")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Transition test to AR space', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Test

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(20), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Teste de transição para espaço RA', INT(0)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_2", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_3", equal(LoadResult(0), INT(0)))
    JUMP('Loc_2')

    Label("Loc_3")

    CallFunction("TransitionARTest", [])
    JUMP('Loc_2')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x8f9a
    set_current_function("EFactorEffects")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1000', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(33), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest6', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1000', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(33), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest6', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1000', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(33), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest6', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_HITUZIN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_HITUZIN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_HITUZIN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1104', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(55), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_ADAMAN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1104', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(55), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_ADAMAN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1104', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(55), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(50), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_ADAMAN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), '', UNDEF(0x0), 'chr0785_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), FLOAT(20.054000854492188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.95699691772461), UNDEF(0x0), FLOAT(174.125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40007), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactorTest', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), '', UNDEF(0x0), 'mon2002_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), FLOAT(20.04399871826172), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(14.319000244140625), UNDEF(0x0), FLOAT(186.08697509765625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40012), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40012), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), '', UNDEF(0x0), 'mon3013', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40008), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40008), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(18), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40039), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40039), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), '', UNDEF(0x0), 'mon0327', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(26), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40040), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40040), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40009), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthEffect', UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40010), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40010), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthEffect', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40011), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthEffect', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), '', UNDEF(0x0), 'mon2003', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), FLOAT(11.530998229980469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.683998107910156), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactorTest', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), '', UNDEF(0x0), 'mon0009_c20', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), FLOAT(-0.14800000190734863), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(17.557998657226562), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1000', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(33), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest6', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1000', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(33), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest6', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1000', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(33), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest6', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_HITUZIN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_HITUZIN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_HITUZIN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1104', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(55), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_ADAMAN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1104', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(55), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_ADAMAN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), '', UNDEF(0x0), 'mon1104', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(55), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(50), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), 'AniEFactorTest_ADAMAN3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), '', UNDEF(0x0), 'chr0785_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), FLOAT(20.054000854492188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.95699691772461), UNDEF(0x0), FLOAT(174.125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40007), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40007), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactorTest', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), '', UNDEF(0x0), 'mon2002_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), FLOAT(20.04399871826172), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(14.319000244140625), UNDEF(0x0), FLOAT(186.08697509765625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40012), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40012), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), '', UNDEF(0x0), 'mon3013', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40008), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40008), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(18), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40039), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40039), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), '', UNDEF(0x0), 'mon0327', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(26), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40040), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40040), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40009), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40009), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthEffect', UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40010), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40010), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthEffect', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), '', UNDEF(0x0), 'mon3013_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40011), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40011), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniStealthEffect', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), '', UNDEF(0x0), 'mon2003', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), FLOAT(11.530998229980469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.683998107910156), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEFactorTest', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), '', UNDEF(0x0), 'mon0009_c20', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), FLOAT(-0.14800000190734863), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(17.557998657226562), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

#Instructions EFactorEffects

    CallFunction("chr_create", [add(INT(40035), INT(1)), '', 'mon1000', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40035), INT(1)), INT(33), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [add(INT(40035), INT(1)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40035), INT(1)), INT(3), 'AniEFactorTest6', FLOAT(0.0), INT(1), INT(3)])
    CallFunction("chr_reset_flag", [add(INT(40035), INT(1)), INT(256)])
    CallFunction("chr_create", [add(INT(40035), INT(2)), '', 'mon1000', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40035), INT(2)), INT(33), FLOAT(0.0), INT(20), INT(180)])
    Command("SetAnimation", [add(INT(40035), INT(2)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40035), INT(2)), INT(3), 'AniEFactorTest6', FLOAT(0.0), INT(1), INT(2)])
    CallFunction("chr_reset_flag", [add(INT(40035), INT(2)), INT(256)])
    CallFunction("chr_create", [add(INT(40035), INT(3)), '', 'mon1000', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40035), INT(3)), INT(33), FLOAT(0.0), INT(30), INT(180)])
    Command("SetAnimation", [add(INT(40035), INT(3)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40035), INT(3)), INT(3), 'AniEFactorTest6', FLOAT(0.0), INT(1), INT(1)])
    CallFunction("chr_reset_flag", [add(INT(40035), INT(3)), INT(256)])
    CallFunction("chr_create", [add(INT(40036), INT(10)), '', 'mon0134', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40036), INT(10)), INT(23), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [add(INT(40036), INT(10)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40036), INT(10)), INT(3), 'AniEFactorTest_HITUZIN3', FLOAT(0.0), INT(1), INT(3)])
    CallFunction("chr_reset_flag", [add(INT(40036), INT(10)), INT(256)])
    CallFunction("chr_create", [add(INT(40036), INT(11)), '', 'mon0134', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40036), INT(11)), INT(23), FLOAT(0.0), INT(20), INT(180)])
    Command("SetAnimation", [add(INT(40036), INT(11)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40036), INT(11)), INT(3), 'AniEFactorTest_HITUZIN3', FLOAT(0.0), INT(1), INT(2)])
    CallFunction("chr_reset_flag", [add(INT(40036), INT(11)), INT(256)])
    CallFunction("chr_create", [add(INT(40036), INT(12)), '', 'mon0134', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40036), INT(12)), INT(23), FLOAT(0.0), INT(30), INT(180)])
    Command("SetAnimation", [add(INT(40036), INT(12)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40036), INT(12)), INT(3), 'AniEFactorTest_HITUZIN3', FLOAT(0.0), INT(1), INT(1)])
    CallFunction("chr_reset_flag", [add(INT(40036), INT(12)), INT(256)])
    CallFunction("chr_create", [add(INT(40037), INT(30)), '', 'mon1104', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40037), INT(30)), INT(55), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [add(INT(40037), INT(30)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40037), INT(30)), INT(3), 'AniEFactorTest_ADAMAN3', FLOAT(0.0), INT(1), INT(3)])
    CallFunction("chr_reset_flag", [add(INT(40037), INT(30)), INT(256)])
    CallFunction("chr_create", [add(INT(40037), INT(31)), '', 'mon1104', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40037), INT(31)), INT(55), FLOAT(0.0), INT(30), INT(180)])
    Command("SetAnimation", [add(INT(40037), INT(31)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40037), INT(31)), INT(3), 'AniEFactorTest_ADAMAN3', FLOAT(0.0), INT(1), INT(2)])
    CallFunction("chr_reset_flag", [add(INT(40037), INT(31)), INT(256)])
    CallFunction("chr_create", [add(INT(40037), INT(32)), '', 'mon1104', INT(0)])
    CallFunction("chr_set_pos", [add(INT(40037), INT(32)), INT(55), FLOAT(0.0), INT(50), INT(180)])
    Command("SetAnimation", [add(INT(40037), INT(32)), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [add(INT(40037), INT(32)), INT(3), 'AniEFactorTest_ADAMAN3', FLOAT(0.0), INT(1), INT(1)])
    CallFunction("chr_reset_flag", [add(INT(40037), INT(32)), INT(256)])
    CallFunction("chr_create", [INT(40007), '', 'chr0785_c01', INT(0)])
    CallFunction("chr_set_pos", [INT(40007), FLOAT(20.054000854492188), FLOAT(0.0), FLOAT(9.95699691772461), FLOAT(174.125)])
    Command("SetAnimation", [INT(40007), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40007), INT(3), 'AniEFactorTest', FLOAT(0.0), INT(1)])
    CallFunction("chr_reset_flag", [INT(40007), INT(256)])
    CallFunction("chr_create", [INT(40012), '', 'mon2002_c10', INT(0)])
    CallFunction("chr_set_pos", [INT(40012), FLOAT(20.04399871826172), FLOAT(0.0), FLOAT(14.319000244140625), FLOAT(186.08697509765625)])
    Command("SetAnimation", [INT(40012), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40012), INT(3), 'AniEFactor', FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(40012), INT(256)])
    CallFunction("chr_create", [INT(40008), '', 'mon3013', INT(0)])
    CallFunction("chr_set_pos", [INT(40008), INT(16), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40008), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40008), INT(3), 'AniEFactor', FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(40008), INT(256)])
    CallFunction("chr_create", [INT(40039), '', 'mon3013_c00', INT(0)])
    CallFunction("chr_set_pos", [INT(40039), INT(16), FLOAT(0.0), INT(18), INT(180)])
    Command("SetAnimation", [INT(40039), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40039), INT(3), 'AniEFactor', FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(40039), INT(256)])
    CallFunction("chr_create", [INT(40040), '', 'mon0327', INT(0)])
    CallFunction("chr_set_pos", [INT(40040), INT(16), FLOAT(0.0), INT(26), INT(180)])
    Command("SetAnimation", [INT(40040), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40040), INT(3), 'AniEFactor', FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(40040), INT(256)])
    CallFunction("chr_create", [INT(40009), '', 'mon3013_c00', INT(0)])
    CallFunction("chr_set_pos", [INT(40009), INT(16), FLOAT(0.0), INT(35), INT(180)])
    Command("SetAnimation", [INT(40009), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40009), INT(3), 'AniStealthEffect', FLOAT(0.8999998569488525)])
    CallFunction("chr_reset_flag", [INT(40009), INT(256)])
    CallFunction("chr_create", [INT(40010), '', 'mon3013_c00', INT(0)])
    CallFunction("chr_set_pos", [INT(40010), INT(11), FLOAT(0.0), INT(35), INT(180)])
    Command("SetAnimation", [INT(40010), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40010), INT(3), 'AniStealthEffect', FLOAT(0.6999998092651367)])
    CallFunction("chr_reset_flag", [INT(40010), INT(256)])
    CallFunction("chr_create", [INT(40011), '', 'mon3013_c00', INT(0)])
    CallFunction("chr_set_pos", [INT(40011), INT(7), FLOAT(0.0), INT(35), INT(180)])
    Command("SetAnimation", [INT(40011), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40011), INT(3), 'AniStealthEffect', FLOAT(0.3999999761581421)])
    CallFunction("chr_reset_flag", [INT(40011), INT(256)])
    CallFunction("chr_create", [INT(40013), '', 'mon2003', INT(0)])
    CallFunction("chr_set_pos", [INT(40013), FLOAT(11.530998229980469), FLOAT(0.0), FLOAT(13.683998107910156), INT(180)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniBtlWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40013), INT(3), 'AniEFactorTest'])
    CallFunction("chr_reset_flag", [INT(40013), INT(256)])
    CallFunction("chr_create", [INT(40014), '', 'mon0009_c20', INT(0)])
    CallFunction("chr_set_pos", [INT(40014), FLOAT(-0.14800000190734863), FLOAT(0.0), FLOAT(17.557998657226562), INT(180)])
    Command("SetAnimation", [INT(40014), INT(2), 'AniBtlWait', FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(40014), INT(256)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9ddd
    set_current_function("TransitionARTest")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5030), UNDEF(0x0), 'event/ev3etc_00', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'event/ev3etc_01', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), FLOAT(182.3289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.3009999990463257), UNDEF(0x0), FLOAT(2.322999954223633), UNDEF(0x0), FLOAT(0.28199994564056396), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(3.2109994888305664), UNDEF(0x0), FLOAT(349.2860107421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.917999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(45.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), INT(180), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(170), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(16), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.75), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(120.00698852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.3009999990463257), UNDEF(0x0), FLOAT(2.322999954223633), UNDEF(0x0), FLOAT(0.28199994564056396), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(3.2109994888305664), UNDEF(0x0), FLOAT(349.2860107421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.917999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(45.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.299999237060547), UNDEF(0x0), FLOAT(3.8999996185302734), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.002499999478459358), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11499997973442078), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(2.9689998626708984), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-1.5729999542236328), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.515998840332031), UNDEF(0x0), FLOAT(21.069000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5030), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5030), UNDEF(0x0), 'event/ev3etc_00', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'event/ev3etc_01', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), FLOAT(182.3289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.3009999990463257), UNDEF(0x0), FLOAT(2.322999954223633), UNDEF(0x0), FLOAT(0.28199994564056396), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(3.2109994888305664), UNDEF(0x0), FLOAT(349.2860107421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.917999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(45.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), INT(180), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(170), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(16), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.75), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(120.00698852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.3009999990463257), UNDEF(0x0), FLOAT(2.322999954223633), UNDEF(0x0), FLOAT(0.28199994564056396), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(3.2109994888305664), UNDEF(0x0), FLOAT(349.2860107421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.917999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(45.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.299999237060547), UNDEF(0x0), FLOAT(3.8999996185302734), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.002499999478459358), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11499997973442078), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(2.9689998626708984), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-1.5729999542236328), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.515998840332031), UNDEF(0x0), FLOAT(21.069000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5030), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TransitionARTest

    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_BEGIN", [INT(0)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("effect_load", [INT(65533), INT(5030), 'event/ev3etc_00', INT(0)])
    CallFunction("effect_load", [INT(65533), INT(5031), 'event/ev3etc_01', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_dynamic_bone_influence", [INT(65533), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("screen_dof_set_focus_range", [INT(200), INT(500), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-2.940999984741211), FLOAT(-92.08999633789062), FLOAT(-13.155998229980469), FLOAT(182.3289794921875)])
    CallFunction("camera_lookat_chr2", [INT(65533), '', FLOAT(0.3009999990463257), FLOAT(2.322999954223633), FLOAT(0.28199994564056396), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65533), FLOAT(3.2109994888305664), FLOAT(349.2860107421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.917999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(45.0), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("screen_transition_ar", [FLOAT(-2.940999984741211), FLOAT(-92.08999633789062), FLOAT(-13.155998229980469), INT(180), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(0.09999999403953552), FLOAT(3.6999998092651367), FLOAT(3.5), FLOAT(2.7709999084472656), FLOAT(1.0379996299743652), FLOAT(3.23799991607666), FLOAT(0.0009999996982514858), INT(170), INT(11), FLOAT(1.0), FLOAT(4.5), INT(1)])
    CallFunction("wait", [FLOAT(3.0)])
    CallFunction("effect_play", [INT(65533), INT(5030), INT(16), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65533), INT(16), INT(65533), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(INT(3), INT(256))])
    CallFunction("wait", [FLOAT(1.75)])
    CallFunction("effect_play", [INT(65533), INT(5031), INT(17), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65533), INT(17), INT(65533), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(INT(3), INT(256))])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_flag", [INT(65533), INT(8)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-711.93701171875), FLOAT(-1858.98974609375), FLOAT(1994.53466796875), FLOAT(120.00698852539062)])
    CallFunction("camera_lookat_chr2", [INT(65533), '', FLOAT(0.3009999990463257), FLOAT(2.322999954223633), FLOAT(0.28199994564056396), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65533), FLOAT(3.2109994888305664), FLOAT(349.2860107421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.917999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(45.0), INT(0), INT(3), INT(-1)])
    CallFunction("screen_dof_set_focus_range", [INT(200), INT(500), FLOAT(0.0), INT(3)])
    CallFunction("screen_transition_ar", [FLOAT(-361.220947265625), FLOAT(-1853.86181640625), FLOAT(1665.53369140625), INT(120), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(0.09999999403953552), FLOAT(3.6999998092651367), FLOAT(3.5), FLOAT(2.7709999084472656), FLOAT(1.0379996299743652), FLOAT(3.23799991607666), FLOAT(0.0009999996982514858), INT(505), INT(30), FLOAT(1.0), FLOAT(0.0), INT(3)])
    CallFunction("fade_in", [FLOAT(0.75), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("effect_set_speed", [INT(65533), INT(17), FLOAT(1.5), FLOAT(3.0), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("screen_zoc_filter_set_param", [FLOAT(-711.93701171875), FLOAT(-1858.98974609375), FLOAT(1994.53466796875), FLOAT(200.0), FLOAT(1.5), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(3.299999237060547), FLOAT(3.8999996185302734), FLOAT(5.0), FLOAT(100.0), FLOAT(0.002499999478459358), FLOAT(5.0), INT(20), FLOAT(0.19999998807907104), FLOAT(15.0), FLOAT(4.0), FLOAT(0.0)])
    CallFunction("screen_zoc_filter_set_intensity", [FLOAT(1.0), FLOAT(1.0), INT(0)])
    CallFunction("screen_zoc_filter_set_radius_ratio", [FLOAT(0.11499997973442078), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("screen_zoc_filter_set_radius_ratio", [FLOAT(1.0), FLOAT(4.25), INT(0)])
    CallFunction("wait", [FLOAT(3.0)])
    CallFunction("screen_transition_ar", [FLOAT(-361.220947265625), FLOAT(-1853.86181640625), FLOAT(1665.53369140625), INT(120), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(0.09999999403953552), FLOAT(3.6999998092651367), FLOAT(3.5), FLOAT(2.7709999084472656), FLOAT(1.0379996299743652), FLOAT(2.9689998626708984), FLOAT(0.0009999996982514858), INT(505), INT(30), FLOAT(0.0), FLOAT(6.0), INT(3)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("screen_zoc_filter_set_intensity", [FLOAT(0.0), FLOAT(2.5), INT(0)])
    CallFunction("wait", [FLOAT(4.5)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(65533), FLOAT(1.0), FLOAT(2.5), '', INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-1.5729999542236328), FLOAT(-0.0), FLOAT(4.515998840332031), FLOAT(21.069000244140625)])
    CallFunction("EVENT_END", [])
    CallFunction("effect_release", [INT(65533), INT(5030), INT(0)])
    CallFunction("effect_release", [INT(65533), INT(5031), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa7c3
    set_current_function("MovieTest")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = ['ed93_ed', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['monitor_obj', UNDEF(0x0), 'M__movie', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MovieTest

    CallFunction("movie_play", ['ed93_ed', INT(0), or1(or1(INT(1), INT(2)), INT(4))])
    CallFunction("map_obj_set_movie", ['monitor_obj', 'M__movie', INT(0), INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa828
    set_current_function("ChrMonitorTest")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a303', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40028), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), '#E[#1c]#M[#1c]#B[#1c]#G[#1c]#L[#1c]#e[#1c]#l[#1c]#g[#1c]#S[#1c]#P[#1c]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40028), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(1.4219398498535156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7893199920654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619937896728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a303', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(40028), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), '#E[#1c]#M[#1c]#B[#1c]#G[#1c]#L[#1c]#e[#1c]#l[#1c]#g[#1c]#S[#1c]#P[#1c]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40028), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(1.4219398498535156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7893199920654297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.619937896728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ChrMonitorTest

    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3etc_02', INT(1)])
    CallFunction("chr_create", [LoadVar("PARAM_6"), 'ef_obj_a303', '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_6"), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("PARAM_6"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_play_animeclip", [LoadVar("PARAM_6"), 'loop', FLOAT(0.0), or1(INT(1), INT(2)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(500), LoadVar("PARAM_6"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    AssignVar("VAR_7", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_6"), INT(0)])
    AssignVar("VAR_8", LoadResult(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    CallFunction("chr_set_monitor", [LoadVar("PARAM_6"), '_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_6"), INT(0)])
    AssignVar("VAR_8", LoadResult(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    CallFunction("chr_create", [INT(40028), LoadVar("PARAM_5"), '', INT(0)])
    CallFunction("chr_register_monitor_chr", [LoadVar("PARAM_6"), INT(40028), INT(0)])
    CallFunction("chr_set_flag", [INT(40028), or1(or1(or1(INT(4), INT(2)), INT(8)), INT(16))])
    CallFunction("chr_reset_flag", [INT(40028), INT(256)])
    CallFunction("chr_face", [INT(40028), '#E[#1c]#M[#1c]#B[#1c]#G[#1c]#L[#1c]#e[#1c]#l[#1c]#g[#1c]#S[#1c]#P[#1c]'])
    Command("SetAnimation", [INT(40028), INT(2), LoadVar("PARAM_4")])
    CallFunction("camera_lookat_chr2", [INT(40028), '', FLOAT(-0.009109999984502792), FLOAT(1.4219398498535156), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_7")])
    CallFunction("camera_rotate_chr", [INT(40028), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_7")])
    CallFunction("camera_distance", [FLOAT(1.7893199920654297), FLOAT(0.0), INT(3), LoadVar("VAR_7")])
    CallFunction("camera_fov", [FLOAT(15.619937896728516), FLOAT(0.0), INT(3), LoadVar("VAR_7")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xab98
    set_current_function("ChrMonitor")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a303', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a303', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ChrMonitor

    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3etc_02', INT(1)])
    CallFunction("chr_create", [LoadVar("PARAM_7"), 'ef_obj_a303', '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_7"), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("PARAM_7"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_play_animeclip", [LoadVar("PARAM_7"), 'loop', FLOAT(0.0), or1(INT(1), INT(2)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3002), INT(501), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(501), LoadVar("PARAM_7"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    AssignVar("VAR_8", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_7"), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_set_monitor", [LoadVar("PARAM_7"), '_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_7"), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_create", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), '', INT(0)])
    CallFunction("chr_register_monitor_chr", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_6"), or1(or1(or1(INT(4), INT(2)), INT(8)), INT(16))])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_6"), INT(256)])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_4")])
    CallFunction("camera_lookat_chr", [LoadVar("PARAM_6"), 'Head', FLOAT(-0.009109999984502792), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_6"), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_distance", [FLOAT(1.389319896697998), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_fov", [FLOAT(19.0), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaee6
    set_current_function("ChrMonitor_Red")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a304', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a304', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ChrMonitor_Red

    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3etc_02', INT(1)])
    CallFunction("chr_create", [LoadVar("PARAM_7"), 'ef_obj_a304', '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_7"), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("PARAM_7"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_play_animeclip", [LoadVar("PARAM_7"), 'loop', FLOAT(0.0), or1(INT(1), INT(2)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(502), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(502), LoadVar("PARAM_7"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_hsv", [INT(65535), INT(502), FLOAT(0.3700000047683716), INT(1), INT(1), FLOAT(0.0), INT(0)])
    AssignVar("VAR_8", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_7"), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_set_monitor", [LoadVar("PARAM_7"), '_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_7"), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_create", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), '', INT(0)])
    CallFunction("chr_register_monitor_chr", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_6"), or1(or1(or1(INT(4), INT(2)), INT(8)), INT(16))])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_6"), INT(256)])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_4")])
    CallFunction("camera_lookat_chr", [LoadVar("PARAM_6"), 'Head', FLOAT(-0.009109999984502792), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_6"), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_distance", [FLOAT(1.389319896697998), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_fov", [FLOAT(19.0), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb26d
    set_current_function("ChrBigMonitor")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/ev3etc_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'M_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/ev3etc_04', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ef_obj_a305', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'M_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ChrBigMonitor

    CallFunction("effect_load", [INT(65535), INT(3006), 'event/ev3etc_04', INT(1)])
    CallFunction("chr_create", [LoadVar("PARAM_7"), 'ef_obj_a305', '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_7"), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("PARAM_7"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_play_animeclip", [LoadVar("PARAM_7"), 'loop', FLOAT(0.0), or1(INT(1), INT(2)), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3006), INT(505), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(505), LoadVar("PARAM_7"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    AssignVar("VAR_8", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_7"), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_set_monitor", [LoadVar("PARAM_7"), 'M_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_get_monitor_offscreen_id", [LoadVar("PARAM_7"), INT(0)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_create", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), '', INT(0)])
    CallFunction("chr_register_monitor_chr", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_6"), or1(or1(or1(INT(4), INT(2)), INT(8)), INT(16))])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_6"), INT(256)])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_4")])
    CallFunction("camera_lookat_chr", [LoadVar("PARAM_6"), 'Head', FLOAT(-0.009109999984502792), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_rotate_chr", [LoadVar("PARAM_6"), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_distance", [FLOAT(1.389319896697998), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    CallFunction("camera_fov", [FLOAT(19.0), FLOAT(0.0), INT(3), LoadVar("VAR_8")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()