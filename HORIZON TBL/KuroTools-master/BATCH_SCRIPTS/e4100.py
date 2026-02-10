from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e4100",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CROSS_FADE",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.25)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_00_07_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_00_07_03_END",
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
	name= "LPST_setting",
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
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
	b0= 0x1,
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
	name= "camera_eye",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_rotate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_set_calc_mode",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_stop",
	input_args  = [UNDEF(0x9)],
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
	name= "chr_attach_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_look_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_blend_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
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
	name= "chr_set_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_stealth",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "event_entry_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_skip_enable",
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
	name= "fade_wait_capture",
	input_args  = [],
	output_args = [],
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
	name= "map_obj_get_monitor_offscreen_id",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "map_obj_register_monitor_chr",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_monitor",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_pos",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_rot",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_wait_delay_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_auto",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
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
	name= "movie_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_blur_level",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x4b14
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
#original file addr: 0x4b26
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
#original file addr: 0x4b3c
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
#original file addr: 0x4b66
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
#original file addr: 0x4b81
    set_current_function("chr_look_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_pos

    Command("Cmd_characters_06", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4bab
    set_current_function("chr_look_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_reset

    Command("Cmd_characters_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4bc6
    set_current_function("chr_stop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_move

    Command("Cmd_characters_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4be1
    set_current_function("chr_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_color

    Command("Cmd_characters_14", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4c15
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
#original file addr: 0x4c44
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
#original file addr: 0x4c73
    set_current_function("camera_rotate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate

    Command("Cmd_camera_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4ca2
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
#original file addr: 0x4cc7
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
#original file addr: 0x4cec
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
#original file addr: 0x4d07
    set_current_function("camera_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_stop

    Command("Cmd_camera_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4d1d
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
#original file addr: 0x4d42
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
#original file addr: 0x4d67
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
#original file addr: 0x4d7d
    set_current_function("wait_prompt")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions wait_prompt

    Command("Cmd_text_01", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4d8a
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
#original file addr: 0x4dc3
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
#original file addr: 0x4dde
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
#original file addr: 0x4dfe
    set_current_function("movie_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions movie_wait

    Command("Cmd_movies_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4e14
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
#original file addr: 0x4e2a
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
#original file addr: 0x4e37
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
#original file addr: 0x4e61
    set_current_function("map_obj_set_monitor")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_monitor

    Command("Cmd_map_20", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4e8b
    set_current_function("map_obj_register_monitor_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_register_monitor_chr

    Command("Cmd_map_22", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4eab
    set_current_function("map_obj_get_monitor_offscreen_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(95), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_get_monitor_offscreen_id

    Command("Cmd_map_5F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4ec2
    set_current_function("map_obj_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_pos

    Command("Cmd_map_25", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4ee7
    set_current_function("map_obj_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_rot

    Command("Cmd_map_26", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4f0c
    set_current_function("map_wait_delay_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(80), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_wait_delay_load

    Command("Cmd_map_50", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4f27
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
#original file addr: 0x4f4c
    set_current_function("chr_set_animeclip_blend_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_blend_easing

    Command("Cmd_characters_2C", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4f6c
    set_current_function("chr_attach_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(88), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_color

    Command("Cmd_characters_58", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4f9c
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
#original file addr: 0x4fb7
    set_current_function("chr_set_stealth")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stealth

    Command("Cmd_characters_6B", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4fdc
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
#original file addr: 0x4ff7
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
#original file addr: 0x5012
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
#original file addr: 0x504b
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
#original file addr: 0x507f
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
#original file addr: 0x509e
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
#original file addr: 0x50b6
    set_current_function("event_skip_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

#Instructions event_skip_enable

    Command("Cmd_event_1A", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x50c3
    set_current_function("event_entry_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_entry_chr

    Command("Cmd_event_1D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x50e3
    set_current_function("fade_wait_capture")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions fade_wait_capture

    Command("Cmd_unknown_1_event_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x50f0
    set_current_function("mes_subtitle_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_subtitle_close_wait

    Command("Cmd_text_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5106
    set_current_function("mes_set_auto")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_auto

    Command("Cmd_text_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x511c
    set_current_function("sound_stop_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_bgm

    Command("Cmd_sound_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5137
    set_current_function("SOUND_PLAY_BGM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'sound.PlayBGM', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SOUND_PLAY_BGM

    Command("Cmd_system_03", [INT(65535), LoadVar("PARAM_0"), 'sound.PlayBGM', LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5177
    set_current_function("screen_dof_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_enable

    Command("Cmd_unknown_8_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x518d
    set_current_function("screen_dof_set_blur_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_blur_level

    Command("Cmd_unknown_8_06", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x51ad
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
#original file addr: 0x51d2
    set_current_function("CROSS_FADE")
    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CROSS_FADE

    CallFunction("fade_in", [LoadVar("PARAM_0"), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5212
    set_current_function("DOF_ON")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_0", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_1")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x52c0
    set_current_function("CHR_ERASE")
    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_ERASE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x52ff
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5308
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_2", isfalse(LoadResult(0)))

    Label("Loc_2")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x535b
    set_current_function("LPST_setting")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_3", LoadResult(0))

    Label("Loc_3")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5380
    set_current_function("OBJECT_setting")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_4", LoadResult(0))

    Label("Loc_4")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x53a5
    set_current_function("EV_00_07_03")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(133), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0059999991208314896), UNDEF(0x0), FLOAT(1.746999740600586), UNDEF(0x0), FLOAT(0.5929999351501465), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(0.8869998455047607), UNDEF(0x0), FLOAT(-2.5939998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['EV_render_2', UNDEF(0x0), 's_render', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['EV_render_2', UNDEF(0x0), INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['EV_render_2', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3189997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), 's_render_1', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), 's_render_2', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), INT(182), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3189997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3189997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.2279999852180481), UNDEF(0x0), FLOAT(0.2709999084472656), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.2279999852180481), UNDEF(0x0), FLOAT(0.2709999084472656), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), FLOAT(0.2279999852180481), UNDEF(0x0), FLOAT(0.2709999084472656), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0318_c00DLC01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0318DLC01', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(21), UNDEF(0x0), FLOAT(0.2279999852180481), UNDEF(0x0), FLOAT(0.2709999084472656), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.07199999690055847), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(54100), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(1.0920000076293945), UNDEF(0x0), FLOAT(0.5929999351501465), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.011999998241662979), UNDEF(0x0), FLOAT(0.9110000133514404), UNDEF(0x0), FLOAT(-2.226999282836914), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.241999626159668), UNDEF(0x0), FLOAT(1.5819997787475586), UNDEF(0x0), FLOAT(0.8469998836517334), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.614999771118164), UNDEF(0x0), FLOAT(34.95899963378906), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.755000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0889997482299805), UNDEF(0x0), FLOAT(1.4439997673034668), UNDEF(0x0), FLOAT(0.9589998722076416), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.2950000762939453), UNDEF(0x0), FLOAT(32.35899353027344), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7779998779296875), UNDEF(0x0), FLOAT(1.303999900817871), UNDEF(0x0), FLOAT(0.9869999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.055000305175781), UNDEF(0x0), FLOAT(-33.96699523925781), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.788999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8779997825622559), UNDEF(0x0), FLOAT(1.434000015258789), UNDEF(0x0), FLOAT(0.7860000133514404), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.654998779296875), UNDEF(0x0), FLOAT(-38.446990966796875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.788999557495117), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.09399998188018799), UNDEF(0x0), FLOAT(1.0159997940063477), UNDEF(0x0), FLOAT(1.0229997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.522998809814453), UNDEF(0x0), FLOAT(-14.393997192382812), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7100000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.056999996304512024), UNDEF(0x0), FLOAT(0.9819998741149902), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.243000030517578), UNDEF(0x0), FLOAT(-11.953998565673828), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7779998779296875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(0.015999995172023773), UNDEF(0x0), FLOAT(1.0309996604919434), UNDEF(0x0), FLOAT(1.0949997901916504), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHakushuSit', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.015999995172023773), UNDEF(0x0), FLOAT(1.0529999732971191), UNDEF(0x0), FLOAT(0.08299997448921204), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.0009994506835938), UNDEF(0x0), FLOAT(-122.33297729492188), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5759999752044678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.60099983215332), UNDEF(0x0), FLOAT(-132.33294677734375), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), 'Green-Haired Boy', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30572), UNDEF(0x0), 'Stupendous! Things are getting even more fun than', UNDEF(0x0), INT(10), UNDEF(0x0), "I'd hoped.", UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41020), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41021), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41022), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHakushuSitEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41547), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(1.044999599456787), UNDEF(0x0), FLOAT(0.935999870300293), UNDEF(0x0), FLOAT(0.9639999866485596), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30573), UNDEF(0x0), 'Hmm...?', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0829997062683105), UNDEF(0x0), FLOAT(0.8889999389648438), UNDEF(0x0), FLOAT(0.7739999294281006), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.522998809814453), UNDEF(0x0), FLOAT(65.68597412109375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0429997444152832), UNDEF(0x0), FLOAT(0.9089999198913574), UNDEF(0x0), FLOAT(0.8659999370574951), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.7220001220703125), UNDEF(0x0), FLOAT(63.576995849609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['EV_render_2', UNDEF(0x0), 'wait_1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), "Old Man's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30574), UNDEF(0x0), '<C1>Campanella, just what is the meaning of this?!', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.053999900817871), UNDEF(0x0), FLOAT(0.8989999294281006), UNDEF(0x0), FLOAT(0.9519999027252197), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.031997680664062), UNDEF(0x0), FLOAT(66.14297485351562), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5159997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.391998291015625), UNDEF(0x0), FLOAT(56.50299072265625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['EV_render_2', UNDEF(0x0), 'wait_2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), 'Old Man in a White Coat', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30575), UNDEF(0x0), "<C1>I got your message. I thought we agreed that you'd be", UNDEF(0x0), INT(10), UNDEF(0x0), 'helping with this, so why are you pulling out at the', UNDEF(0x0), INT(10), UNDEF(0x0), 'last second?!', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07699999213218689), UNDEF(0x0), FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(0.06799998879432678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7189998626708984), UNDEF(0x0), FLOAT(0.9659998416900635), UNDEF(0x0), FLOAT(0.6380000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.047999992966651917), UNDEF(0x0), FLOAT(1.0779995918273926), UNDEF(0x0), FLOAT(0.03099999576807022), UNDEF(0x0), INT(40), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5720000267028809), UNDEF(0x0), FLOAT(0.9539999961853027), UNDEF(0x0), FLOAT(0.6159999370574951), UNDEF(0x0), INT(40), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaSit', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(1), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30576), UNDEF(0x0), 'Sorry, my bad! I just got really busy here all of', UNDEF(0x0), INT(10), UNDEF(0x0), 'a sudden.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30577), UNDEF(0x0), 'Everything on the surface has gotten so complicated,', UNDEF(0x0), INT(10), UNDEF(0x0), "I don't have any time left to be helping out behind", UNDEF(0x0), INT(10), UNDEF(0x0), 'the scenes.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30578), UNDEF(0x0), "<C1>Tch. It's far too late to back out now! Besides, isn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'Harwood freed up?!', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30579), UNDEF(0x0), "<C1>I'm well aware that someone needs to act as an", UNDEF(0x0), INT(10), UNDEF(0x0), 'observer, but just leave it to him and Isselee!', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1519999504089355), UNDEF(0x0), FLOAT(0.7899999618530273), UNDEF(0x0), FLOAT(0.7779998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.879997253417969), UNDEF(0x0), FLOAT(63.49598693847656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2639999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.109999656677246), UNDEF(0x0), FLOAT(0.8599998950958252), UNDEF(0x0), FLOAT(0.8899998664855957), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.359996795654297), UNDEF(0x0), FLOAT(61.615997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.172999382019043), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaTeburiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30580), UNDEF(0x0), "Weeell, that'll be tough, seeing as the old man left on", UNDEF(0x0), INT(10), UNDEF(0x0), 'a business trip yesterday.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30581), UNDEF(0x0), "He asked me to just, 'keep things moving along.'", UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30582), UNDEF(0x0), '<C1>What?!', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(1.0529999732971191), UNDEF(0x0), FLOAT(0.08499997854232788), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1599998474121094), UNDEF(0x0), FLOAT(176.53594970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47200000286102295), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06700000166893005), UNDEF(0x0), FLOAT(1.059000015258789), UNDEF(0x0), FLOAT(0.08799999952316284), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4799998998641968), UNDEF(0x0), FLOAT(171.33599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30583), UNDEF(0x0), 'Yep. He said it was part of the third plan and', UNDEF(0x0), INT(10), UNDEF(0x0), 'approved by you-know-who.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30584), UNDEF(0x0), "And thanks to that, I'm utterly swamped with work!", UNDEF(0x0), INT(10), UNDEF(0x0), 'The best I can do is help you out here and there in', UNDEF(0x0), INT(10), UNDEF(0x0), 'my spare time.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0369997024536133), UNDEF(0x0), FLOAT(0.9119999408721924), UNDEF(0x0), FLOAT(0.9539999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.522994995117188), UNDEF(0x0), FLOAT(63.524993896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.114999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.76300048828125), UNDEF(0x0), FLOAT(58.60499572753906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4569997787475586), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[7]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30585), UNDEF(0x0), "<C1>Ugh, forget it, then! I don't need your help!", UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_6#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30586), UNDEF(0x0), '<C1>Damn you, Harwood... I cooperate with you on every', UNDEF(0x0), INT(10), UNDEF(0x0), 'possible occasion and this is what I get in return?!', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30587), UNDEF(0x0), "<C1>Fine. Since it's come to this, I'll simply have to go to", UNDEF(0x0), INT(10), UNDEF(0x0), "the Enforcers who are available, even if they're still", UNDEF(0x0), INT(10), UNDEF(0x0), 'wet behind the ears.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41452), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['EV_render_2', UNDEF(0x0), 'defolt', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1640000343322754), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(1.6039996147155762), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.748999834060669), UNDEF(0x0), FLOAT(1.1349997520446777), UNDEF(0x0), FLOAT(-0.30299997329711914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2529997825622559), UNDEF(0x0), FLOAT(0.806999921798706), UNDEF(0x0), FLOAT(1.5109996795654297), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(0.994999885559082), UNDEF(0x0), FLOAT(1.25600004196167), UNDEF(0x0), FLOAT(1.6089997291564941), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30588), UNDEF(0x0), "The new Enforcers? I don't think our two newest", UNDEF(0x0), INT(10), UNDEF(0x0), 'members are really in a state to help at the moment.', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(1.190000057220459), UNDEF(0x0), FLOAT(0.6139998435974121), UNDEF(0x0), FLOAT(1.4779996871948242), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.020999997854232788), UNDEF(0x0), FLOAT(1.0520000457763672), UNDEF(0x0), FLOAT(0.16899996995925903), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.920000076293945), UNDEF(0x0), FLOAT(-152.2239990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4390000104904175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.880000114440918), UNDEF(0x0), FLOAT(-159.4239501953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30589), UNDEF(0x0), 'Hmm... Might be kinda tough for most of the others,', UNDEF(0x0), INT(10), UNDEF(0x0), 'too...', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), FLOAT(-0.4649999141693115), UNDEF(0x0), FLOAT(1.059000015258789), UNDEF(0x0), FLOAT(0.45799994468688965), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(130.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(-0.4649999141693115), UNDEF(0x0), FLOAT(1.059000015258789), UNDEF(0x0), FLOAT(0.45799994468688965), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv50180', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4559999704360962), UNDEF(0x0), FLOAT(1.0190000534057617), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.799999237060547), UNDEF(0x0), FLOAT(-82.74398803710938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6579999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4670000076293945), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), 'wait_1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30590), UNDEF(0x0), '...but these two might just have a bit of time.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41549), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.42699992656707764), UNDEF(0x0), FLOAT(1.0249996185302734), UNDEF(0x0), FLOAT(0.5230000019073486), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0399999618530273), UNDEF(0x0), FLOAT(1.4559998512268066), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1469998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5019998550415039), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(0.5249998569488525), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(42161), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(42161), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), 'wait_2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), "Girl's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30591), UNDEF(0x0), '<C1>Oopsie! Sowwy, Campy! Had to pause the stream real', UNDEF(0x0), INT(10), UNDEF(0x0), 'quick, yanno?', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), "Man's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30593), UNDEF(0x0), "<C1>Greetings. It would appear you're in the middle of", UNDEF(0x0), INT(10), UNDEF(0x0), "your observation duties. I take it you're looking for", UNDEF(0x0), INT(10), UNDEF(0x0), 'assistance?', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.08100000023841858), UNDEF(0x0), FLOAT(1.0249996185302734), UNDEF(0x0), FLOAT(0.04899999499320984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2799997329711914), UNDEF(0x0), FLOAT(173.095947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5639998912811279), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.06700000166893005), UNDEF(0x0), FLOAT(1.0349998474121094), UNDEF(0x0), FLOAT(0.05499999225139618), UNDEF(0x0), INT(35), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.920000076293945), UNDEF(0x0), FLOAT(160.69598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSit', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[0#270w1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30594), UNDEF(0x0), "Heehee. Perceptive as usual. I like it! That said, I'm", UNDEF(0x0), INT(10), UNDEF(0x0), 'not the one in need of help this time around.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30595), UNDEF(0x0), "I'd like you two to give the professor a hand with his", UNDEF(0x0), INT(10), UNDEF(0x0), 'project.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30596), UNDEF(0x0), "<C1>Ah. 'Twas something to do with Marduk, if I recall", UNDEF(0x0), INT(10), UNDEF(0x0), 'correctly.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30597), UNDEF(0x0), '<C1>Ugh, THAT prof...? Well, I guess I do owe him a', UNDEF(0x0), INT(10), UNDEF(0x0), "favor, so, as long as he's cool with me working", UNDEF(0x0), INT(10), UNDEF(0x0), 'remotely.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4779999256134033), UNDEF(0x0), FLOAT(0.9919998645782471), UNDEF(0x0), FLOAT(0.4099999666213989), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.679998397827148), UNDEF(0x0), FLOAT(-77.54397583007812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5190000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSitEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30598), UNDEF(0x0), "Much appreciated. Even though this isn't a front and", UNDEF(0x0), INT(10), UNDEF(0x0), "center job, it's still very important...", UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.022999994456768036), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(0.07099997997283936), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6729998588562012), UNDEF(0x0), FLOAT(1.0720000267028809), UNDEF(0x0), FLOAT(0.4509999752044678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(1.0949997901916504), UNDEF(0x0), FLOAT(0.06899997591972351), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7259998321533203), UNDEF(0x0), FLOAT(1.0219998359680176), UNDEF(0x0), FLOAT(0.48299992084503174), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['EV_render_1', UNDEF(0x0), FLOAT(-1.0469999313354492), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.625), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(41550), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E[#70s1#180w#50s2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(30599), UNDEF(0x0), "After all, it's part of her final plan. The long awaited", UNDEF(0x0), INT(10), UNDEF(0x0), 'third phase...<w1900>the Eternal Recurrence Plan.', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_00_07_03

    CallFunction("EVENT_BEGIN", [INT(133)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0059999991208314896), FLOAT(1.746999740600586), FLOAT(0.5929999351501465), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.013999998569488525), FLOAT(0.8869998455047607), FLOAT(-2.5939998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(179), '', '', INT(0)])
    CallFunction("chr_create", [INT(181), '', '', INT(0)])
    CallFunction("chr_create", [INT(176), '', '', INT(0)])
    CallFunction("chr_create", [INT(182), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(179), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(181), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(176), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(181)])
    CallFunction("CHR_ERASE", [INT(176)])
    CallFunction("CHR_ERASE", [INT(182)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSit', INT(0)])
    CallFunction("map_obj_set_monitor", ['EV_render_2', 's_render', INT(1), INT(1), INT(0)])
    CallFunction("map_obj_register_monitor_chr", ['EV_render_2', INT(181), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("map_obj_get_monitor_offscreen_id", ['EV_render_2', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat_chr2", [INT(181), 'Head', FLOAT(-0.0), FLOAT(0.04999999701976776), FLOAT(-0.0), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_rotate_chr", [INT(181), FLOAT(0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_distance", [FLOAT(1.3189997673034668), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("map_obj_set_monitor", ['EV_render_1', 's_render_1', INT(1), INT(1), INT(0)])
    CallFunction("map_obj_register_monitor_chr", ['EV_render_1', INT(176), INT(0)])
    CallFunction("map_obj_set_monitor", ['EV_render_1', 's_render_2', INT(1), INT(1), INT(1)])
    CallFunction("map_obj_register_monitor_chr", ['EV_render_1', INT(182), INT(1)])
    CallFunction("map_obj_get_monitor_offscreen_id", ['EV_render_1', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat_chr2", [INT(176), 'Head', FLOAT(-0.0), FLOAT(0.04999999701976776), FLOAT(-0.0), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_rotate_chr", [INT(176), FLOAT(0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_distance", [FLOAT(1.3189997673034668), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("map_obj_get_monitor_offscreen_id", ['EV_render_1', INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat_chr2", [INT(182), 'Head', FLOAT(-0.0), FLOAT(0.04999999701976776), FLOAT(-0.0), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_rotate_chr", [INT(182), FLOAT(0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("camera_distance", [FLOAT(1.3189997673034668), INT(0), INT(3), LoadVar("VAR_0")])
    CallFunction("chr_set_flag", [INT(176), INT(16)])
    CallFunction("chr_set_flag", [INT(181), INT(16)])
    CallFunction("chr_set_flag", [INT(182), INT(16)])
    CallFunction("chr_set_color", [INT(181), FLOAT(0.2279999852180481), FLOAT(0.2709999084472656), FLOAT(0.3700000047683716), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(176), FLOAT(0.2279999852180481), FLOAT(0.2709999084472656), FLOAT(0.3700000047683716), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(182), FLOAT(0.2279999852180481), FLOAT(0.2709999084472656), FLOAT(0.3700000047683716), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(176), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(182), INT(1), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(176), INT(3), 'AniDetachEqu0318_c00DLC01'])
    Command("SetAnimation", [INT(176), INT(3), 'AniAttachEqu0318DLC01'])
    CallFunction("chr_attach_set_color", [INT(176), INT(21), FLOAT(0.2279999852180481), FLOAT(0.2709999084472656), FLOAT(0.3700000047683716), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(179), FLOAT(0.0), FLOAT(0.0), FLOAT(0.07199999690055847), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(54100)])
    CallFunction("sound_play_se", [INT(42160), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-0.009999997913837433), FLOAT(1.0920000076293945), FLOAT(0.5929999351501465), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.011999998241662979), FLOAT(0.9110000133514404), FLOAT(-2.226999282836914), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(10), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(1), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.241999626159668), FLOAT(1.5819997787475586), FLOAT(0.8469998836517334), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.614999771118164), FLOAT(34.95899963378906), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.755000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.0889997482299805), FLOAT(1.4439997673034668), FLOAT(0.9589998722076416), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.2950000762939453), FLOAT(32.35899353027344), FLOAT(3.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-1.7779998779296875), FLOAT(1.303999900817871), FLOAT(0.9869999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.055000305175781), FLOAT(-33.96699523925781), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.788999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.8779997825622559), FLOAT(1.434000015258789), FLOAT(0.7860000133514404), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.654998779296875), FLOAT(-38.446990966796875), FLOAT(-3.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.788999557495117), INT(4), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.09399998188018799), FLOAT(1.0159997940063477), FLOAT(1.0229997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.522998809814453), FLOAT(-14.393997192382812), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7100000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.056999996304512024), FLOAT(0.9819998741149902), FLOAT(1.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.243000030517578), FLOAT(-11.953998565673828), FLOAT(3.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7779998779296875), INT(4), INT(0), INT(-1)])
    CallFunction("chr_look_pos", [INT(179), FLOAT(0.015999995172023773), FLOAT(1.0309996604919434), FLOAT(1.0949997901916504), FLOAT(0.5)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSitKeep', FLOAT(0.6999998092651367)])
    CallFunction("sound_stop_se", [INT(42160), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(3)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvHakushuSit', FLOAT(0.3999999761581421), FLOAT(1.1999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.015999995172023773), FLOAT(1.0529999732971191), FLOAT(0.08299997448921204), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.0009994506835938), FLOAT(-122.33297729492188), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5759999752044678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.60099983215332), FLOAT(-132.33294677734375), FLOAT(-5.0), INT(20), INT(0), INT(-1)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(179), 'Garoto de Cabelo Verde'])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E[5]#M_0#B_0>', INT(11), INT(30572), 'Estupendo! As coisas estão ficando ainda mais divertidas do que', INT(10), 'eu esperava.'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_play_se", [INT(41020), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41021), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41022), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvHakushuSitEnd'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(41547), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_pos", [INT(179), FLOAT(1.044999599456787), FLOAT(0.935999870300293), FLOAT(0.9639999866485596), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30573), 'Hmm...?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSit', FLOAT(0.5)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(179), INT(3), INT(1)])
    CallFunction("sound_play_se", [INT(42160), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSitKeep', FLOAT(0.5)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(179), INT(3), INT(1)])
    CallFunction("sound_stop_se", [INT(42160), FLOAT(0.19999998807907104)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(1.0829997062683105), FLOAT(0.8889999389648438), FLOAT(0.7739999294281006), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.522998809814453), FLOAT(65.68597412109375), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.09999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0429997444152832), FLOAT(0.9089999198913574), FLOAT(0.8659999370574951), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.7220001220703125), FLOAT(63.576995849609375), FLOAT(1.0), INT(10), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_render_2', 'wait_1', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_set_display_name", [INT(181), 'Voz de Velho'])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E_6#M_6#B_0>', INT(11), INT(30574), '<C1>Campanella, qual é o significado disso?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(181), ''])
    CallFunction("camera_lookat", [FLOAT(1.053999900817871), FLOAT(0.8989999294281006), FLOAT(0.9519999027252197), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.031997680664062), FLOAT(66.14297485351562), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5159997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.391998291015625), FLOAT(56.50299072265625), FLOAT(1.0), INT(12), INT(0), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniSitWait', INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.75), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_render_2', 'wait_2', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_set_display_name", [INT(181), 'Velho de Jaleco Branco'])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E_6#M_6#B_0>', INT(11), INT(30575), '<C1>Recebi sua mensagem. Achei que tínhamos concordado que você', INT(10), 'ajudaria com isso, então por que está caindo fora no', INT(10), 'último segundo?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.07699999213218689), FLOAT(1.0479998588562012), FLOAT(0.06799998879432678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.7189998626708984), FLOAT(0.9659998416900635), FLOAT(0.6380000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.047999992966651917), FLOAT(1.0779995918273926), FLOAT(0.03099999576807022), INT(40), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.5720000267028809), FLOAT(0.9539999961853027), FLOAT(0.6159999370574951), INT(40), INT(2), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvRyoteAtamaSit', FLOAT(0.3999999761581421), INT(1), INT(256)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E[9]#M_0#B_0>', INT(11), INT(30576), 'Foi mal, erro meu! É que fiquei muito ocupado aqui de', INT(10), 'repente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_8#M_0#B_0>', INT(11), INT(30577), 'Tudo na superfície ficou tão complicado,', INT(10), 'que não tenho mais tempo para ajudar nos', INT(10), 'bastidores.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E_8#M_2#B_0>', INT(11), INT(30578), '<C1>Tsc. É tarde demais para desistir agora! Além disso, o', INT(10), 'Harwood não está livre?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E_6#M_2#B_0>', INT(11), INT(30579), '<C1>Estou bem ciente de que alguém precisa agir como', INT(10), 'observador, mas deixe isso para ele e para a Isselee!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.1519999504089355), FLOAT(0.7899999618530273), FLOAT(0.7779998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.879997253417969), FLOAT(63.49598693847656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2639999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.109999656677246), FLOAT(0.8599998950958252), FLOAT(0.8899998664855957), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.359996795654297), FLOAT(61.615997314453125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.172999382019043), INT(15), INT(2), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvRyoteAtamaTeburiSit', INT(-1), INT(1), INT(256)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30580), 'Beeem, vai ser difícil, já que o velho saiu numa', INT(10), 'viagem de negócios ontem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30581), "Ele me pediu apenas para 'manter as coisas andando'."])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), INT(15), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(30582), '<C1>O quê?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.02499999850988388), FLOAT(1.0529999732971191), FLOAT(0.08499997854232788), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1599998474121094), FLOAT(176.53594970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.47200000286102295), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.06700000166893005), FLOAT(1.059000015258789), FLOAT(0.08799999952316284), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.4799998998641968), FLOAT(171.33599853515625), FLOAT(-0.0), INT(15), INT(0), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvRyoteAtamaSitEnd', INT(-1), INT(1), INT(256)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30583), 'É. Ele disse que fazia parte do terceiro plano e', INT(10), 'foi aprovado por você-sabe-quem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_8#M_0#B_0>', INT(11), INT(30584), 'E graças a isso, estou totalmente atolado de trabalho!', INT(10), 'O melhor que posso fazer é te ajudar aqui e ali no', INT(10), 'meu tempo livre.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.0369997024536133), FLOAT(0.9119999408721924), FLOAT(0.9539999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.522994995117188), FLOAT(63.524993896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.114999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.76300048828125), FLOAT(58.60499572753906), FLOAT(-0.0), INT(20), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4569997787475586), INT(20), INT(0), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSitKeep', INT(0)])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E[7]#M_6#B_0>', INT(11), INT(30585), '<C1>Ugh, esquece, então! Não preciso da sua ajuda!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E_6#M_2#B[3]>', INT(11), INT(30586), '<C1>Maldito seja, Harwood... Eu coopero com você em todas as', INT(10), 'ocasiões possíveis e é isso que recebo em troca?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), INT(15), '<#E[7]#M_2#B_0>', INT(11), INT(30587), '<C1>Tudo bem. Já que chegamos a esse ponto, terei simplesmente que ir até', INT(10), 'os Executores que estão disponíveis, mesmo que ainda sejam', INT(10), 'iniciantes.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(41452), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_render_2', 'defolt', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.1640000343322754), FLOAT(0.9939999580383301), FLOAT(1.6039996147155762), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.748999834060669), FLOAT(1.1349997520446777), FLOAT(-0.30299997329711914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.2529997825622559), FLOAT(0.806999921798706), FLOAT(1.5109996795654297), INT(10), INT(2), INT(-1)])
    CallFunction("chr_look_pos", [INT(179), FLOAT(0.994999885559082), FLOAT(1.25600004196167), FLOAT(1.6089997291564941), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_8#M_0#B_0>', INT(11), INT(30588), 'Os novos Executores? Não acho que nossos dois membros', INT(10), 'mais novos estejam realmente em condições de ajudar no momento.'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_look_pos", [INT(179), FLOAT(1.190000057220459), FLOAT(0.6139998435974121), FLOAT(1.4779996871948242), FLOAT(0.6999998092651367)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(179), '#E[1]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(179), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.020999997854232788), FLOAT(1.0520000457763672), FLOAT(0.16899996995925903), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.920000076293945), FLOAT(-152.2239990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4390000104904175), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.880000114440918), FLOAT(-159.4239501953125), FLOAT(-0.0), INT(10), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E[1]#M_2#B_0>', INT(11), INT(30589), 'Hmm... Pode ser meio difícil para a maioria dos outros', INT(10), 'também...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("map_obj_set_pos", ['EV_render_1', FLOAT(-0.4649999141693115), FLOAT(1.059000015258789), FLOAT(0.45799994468688965)])
    CallFunction("map_obj_set_rot", ['EV_render_1', INT(15), FLOAT(130.0), INT(0)])
    CallFunction("chr_look_pos", [INT(179), FLOAT(-0.4649999141693115), FLOAT(1.059000015258789), FLOAT(0.45799994468688965), FLOAT(0.5)])
    CallFunction("chr_face", [INT(179), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(179), INT(2), 'AniEv50180'])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(-0.4559999704360962), FLOAT(1.0190000534057617), FLOAT(0.44999992847442627), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.799999237060547), FLOAT(-82.74398803710938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6579999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4670000076293945), INT(10), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("map_obj_play_animeclip", ['EV_render_1', 'wait_1', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30590), '...mas esses dois talvez tenham um tempinho.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSit', INT(-1)])
    CallFunction("sound_play_se", [INT(41549), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvKeyboardSitKeep', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.42699992656707764), FLOAT(1.0249996185302734), FLOAT(0.5230000019073486), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.0399999618530273), FLOAT(1.4559998512268066), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1469998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5019998550415039), FLOAT(1.0239996910095215), FLOAT(0.5249998569488525), INT(15), INT(2), INT(-1)])
    CallFunction("sound_play_se", [INT(42161), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_se", [INT(42161), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.75), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_render_1', 'wait_2', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_set_display_name", [INT(182), 'Voz de Garota'])
    Command("Cmd_text_06", [INT(182), INT(15), '<#E_8#M_0#B_0>', INT(11), INT(30591), '<C1>Ops! Desculpa, Campy! Tive que pausar a live bem', INT(10), 'rapidinho, saca?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(176), 'Voz Masculina'])
    Command("Cmd_text_06", [INT(176), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30593), '<C1>Saudações. Parece que você está no meio de', INT(10), 'seus deveres de observação. Presumo que esteja procurando', INT(10), 'ajuda?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.08100000023841858), FLOAT(1.0249996185302734), FLOAT(0.04899999499320984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.2799997329711914), FLOAT(173.095947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5639998912811279), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.06700000166893005), FLOAT(1.0349998474121094), FLOAT(0.05499999225139618), INT(35), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.920000076293945), FLOAT(160.69598388671875), FLOAT(-0.0), INT(35), INT(2), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvSianSit', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E[0#270w1]#M_0#B_0>', INT(11), INT(30594), 'Hihi. Perceptiva como sempre. Gostei! Dito isso, não', INT(10), 'sou eu quem precisa de ajuda desta vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30595), 'Eu gostaria que vocês dois dessem uma mãozinha ao professor com o', INT(10), 'projeto dele.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(30596), '<C1>Ah. Tinha algo a ver com a Marduk, se bem me', INT(10), 'lembro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), INT(15), '<#E_8#M_0#B_0>', INT(11), INT(30597), '<C1>Ugh, AQUELE professor...? Bom, acho que tô devendo', INT(10), "uma pra ele, então, desde que ele não ligue d'eu trabalhar", INT(10), 'remotamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.4779999256134033), FLOAT(0.9919998645782471), FLOAT(0.4099999666213989), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.679998397827148), FLOAT(-77.54397583007812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5190000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(10), INT(0), INT(-1)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvSianSitEnd', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E[1]#M_0#B_0>', INT(11), INT(30598), 'Agradeço muito. Mesmo que não seja um trabalho na', INT(10), 'linha de frente, ainda é muito importante...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.022999994456768036), FLOAT(1.0319995880126953), FLOAT(0.07099997997283936), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.6729998588562012), FLOAT(1.0720000267028809), FLOAT(0.4509999752044678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.023999996483325958), FLOAT(1.0949997901916504), FLOAT(0.06899997591972351), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.7259998321533203), FLOAT(1.0219998359680176), FLOAT(0.48299992084503174), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("map_obj_set_pos", ['EV_render_1', FLOAT(-1.0469999313354492), FLOAT(0.9499998092651367), FLOAT(0.625)])
    CallFunction("sound_play_se", [INT(41550), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(179), INT(15), '<#E[#70s1#180w#50s2]#M_0#B_0>', INT(11), INT(30599), 'Afinal, é parte do plano final dela. A tão aguardada', INT(10), 'terceira fase...<w1900>o Plano do Eterno Retorno.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(4.5)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x8362
    set_current_function("EV_00_07_03_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = ['ed93_op', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.ChapterEnd', UNDEF(0x0)],
    )

#Instructions EV_00_07_03_END

    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("movie_play", ['ed93_op', INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("movie_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunctionFromAnotherScript("system", "ChapterEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()