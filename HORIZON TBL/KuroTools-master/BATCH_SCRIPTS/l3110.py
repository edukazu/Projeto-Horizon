from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l3110",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_DISABLE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SET_BIKE_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEvRideBikeWait', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CN_20_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_20_00_01_END",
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
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "MoveCar_L3110",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L3110_Setting",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to_path",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(-1.0), INT(1), INT(0), FLOAT(3.0), FLOAT(0.0)],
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
	name= "chr_reset_dynamic_bone",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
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
	name= "chr_set_move_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_stand_type",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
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

    add_function(
	name= "map_start_loop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_se_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
#original file addr: 0x2ad8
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
#original file addr: 0x2aea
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
#original file addr: 0x2b00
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
#original file addr: 0x2b2a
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
#original file addr: 0x2b45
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
#original file addr: 0x2b60
    set_current_function("chr_move_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to

    Command("Cmd_characters_09", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2b94
    set_current_function("chr_wait_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_move

    Command("Cmd_characters_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2baa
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
#original file addr: 0x2bc5
    set_current_function("chr_set_move_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_easing

    Command("Cmd_characters_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2be5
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
#original file addr: 0x2c0f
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
#original file addr: 0x2c3e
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
#original file addr: 0x2c6d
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
#original file addr: 0x2c92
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
#original file addr: 0x2cb7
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
#original file addr: 0x2cd2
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
#original file addr: 0x2cf7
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
#original file addr: 0x2d1c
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
#original file addr: 0x2d32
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
#original file addr: 0x2d3f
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
#original file addr: 0x2d78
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
#original file addr: 0x2d93
    set_current_function("sound_set_se_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_se_volume

    Command("Cmd_sound_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2db3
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
#original file addr: 0x2dc9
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
#original file addr: 0x2dd6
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
#original file addr: 0x2dec
    set_current_function("map_start_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_start_loop_move

    Command("Cmd_map_1C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e07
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
#original file addr: 0x2e22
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
#original file addr: 0x2e47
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
#original file addr: 0x2e62
    set_current_function("chr_reset_dynamic_bone")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(97), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_dynamic_bone

    Command("Cmd_characters_61", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e82
    set_current_function("chr_move_to_path")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(136), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_path

    Command("Cmd_characters_88", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ebb
    set_current_function("chr_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_chr

    Command("Cmd_characters_8C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2eea
    set_current_function("chr_set_stand_type")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(144), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stand_type

    Command("Cmd_characters_90", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f0f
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
#original file addr: 0x2f2a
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
#original file addr: 0x2f49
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
#original file addr: 0x2f61
    set_current_function("EVENT_NEXT")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventNext', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_NEXT

    CallFunctionFromAnotherScript("system", "OnEventNext", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f85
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
#original file addr: 0x2f92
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
#original file addr: 0x2fb2
    set_current_function("CHR_DISABLE")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions CHR_DISABLE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ff1
    set_current_function("CHR_SET_BIKE_RIDE")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_BIKE_RIDE

    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3071
    set_current_function("Init")
    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['t_mon_l3110', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(35027), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(35385), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(35386), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_l3110'])
    CallFunction("flag", [INT(35027)])
    AssignVar("VAR_0", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(35385)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(35386)])
    JumpWhenFalse("Loc_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.5)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("map_start_loop_move", [FLOAT(-20.0), FLOAT(0.5)])

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3118
    set_current_function("MoveCar_L3110")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar060', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar072', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'MoveCar_L3110_Setting', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'MoveCar_L3110_Setting', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'MoveCar_L3110_Setting', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'MoveCar_L3110_Setting', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'MoveCar_L3110_Setting', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'MoveCar_L3110_Setting', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

#Instructions MoveCar_L3110

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar060', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar072', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar021', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'MoveCar_L3110_Setting', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'MoveCar_L3110_Setting', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'MoveCar_L3110_Setting', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'MoveCar_L3110_Setting', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'MoveCar_L3110_Setting', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'MoveCar_L3110_Setting', INT(4), FLOAT(0.8999998569488525)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33cd
    set_current_function("MoveCar_L3110_Setting")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'walk', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane1', UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane2', UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane3', UNDEF(0x0), INT(-4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane4', UNDEF(0x0), INT(-4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane1', UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane2', UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane3', UNDEF(0x0), INT(-4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'lane4', UNDEF(0x0), INT(-4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MoveCar_L3110_Setting

    CallFunction("chr_set_flag", [INT(65534), INT(8)])
    CallFunction("chr_set_stand_type", [INT(65534), INT(1), FLOAT(1.6999998092651367), INT(3)])
    CallFunction("chr_play_animeclip", [INT(65534), 'walk', FLOAT(0.0), INT(1), INT(0)])
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_1"), INT(1)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane1', INT(30), LoadVar("PARAM_0"), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_1"), INT(2)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane2', INT(30), LoadVar("PARAM_0"), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_1"), INT(3)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane3', INT(-4), LoadVar("PARAM_0"), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])
    JUMP('Loc_3')

    Label("Loc_5")

    JumpWhenFalse("Loc_3", equal(LoadVar("PARAM_1"), INT(4)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane4', INT(-4), LoadVar("PARAM_0"), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])

    Label("Loc_3")

    CallFunction("chr_set_move_easing", [INT(65534), INT(0), INT(0)])

    Label("Loc_11")

    JumpWhenFalse("Loc_6", INT(1))
    CallFunction("chr_wait_move", [INT(65534)])
    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_1"), INT(1)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane1', INT(30), FLOAT(0.0), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])
    JUMP('Loc_8')

    Label("Loc_7")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_1"), INT(2)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane2', INT(30), FLOAT(0.0), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])
    JUMP('Loc_8')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_1"), INT(3)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane3', INT(-4), FLOAT(1.0), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])
    JUMP('Loc_8')

    Label("Loc_10")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_1"), INT(4)))
    CallFunction("chr_move_to_path", [INT(65534), 'lane4', INT(-4), FLOAT(1.0), INT(0), INT(32), FLOAT(3.0), FLOAT(0.0)])

    Label("Loc_8")

    CallFunction("chr_set_move_easing", [INT(65534), INT(0), INT(0)])
    JUMP('Loc_11')

    Label("Loc_6")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3748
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
#-------------------------
#original file addr: 0x3760
    set_current_function("CN_20_00_01")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(3321), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2950000762939453), UNDEF(0x0), FLOAT(0.8190000057220459), UNDEF(0x0), FLOAT(6.642999649047852), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6440000534057617), UNDEF(0x0), FLOAT(139.0169677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.493000030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vbike011', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'veh5001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vbike040', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40551), UNDEF(0x0), '', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40552), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40553), UNDEF(0x0), '', UNDEF(0x0), 'AniEvRideScooterRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniLightOn', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'walk', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.464999198913574), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1529998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(1.1649999618530273), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.6829986572265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.359999656677246), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.464999198913574), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(28.51099395751953), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(1.1649999618530273), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(27.357994079589844), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(5.6829986572265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(25.99799346923828), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7079999446868896), UNDEF(0x0), FLOAT(0.8669998645782471), UNDEF(0x0), FLOAT(13.657997131347656), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9259998798370361), UNDEF(0x0), FLOAT(7.841999053955078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0989990234375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(36700), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40171), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4589996337890625), UNDEF(0x0), FLOAT(1.2729997634887695), UNDEF(0x0), FLOAT(29.259994506835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.68699836730957), UNDEF(0x0), FLOAT(-133.72698974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4730000495910645), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), "<K>So how's that Red Star workin' out for you?", UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B[7]>', UNDEF(0x0), 'I heard they put a heavy focus on speed, and it shows.', UNDEF(0x0), INT(10), UNDEF(0x0), "It's like I'm cutting through the wind.", UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "It's also pretty nice driving down such a long,", UNDEF(0x0), INT(10), UNDEF(0x0), 'well-maintained road.', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[1]#M_4#B_0>', UNDEF(0x0), "<K>Republic roads are so smooth, you can't help but", UNDEF(0x0), INT(10), UNDEF(0x0), 'wanna put the pedal to the metal.', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9240000247955322), UNDEF(0x0), FLOAT(1.4179997444152832), UNDEF(0x0), FLOAT(27.177993774414062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.808998107910156), UNDEF(0x0), FLOAT(-148.177001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.170999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), "But my ETWS ain't nothing to laugh at, either.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Wanna race?', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_8#M_2#B[7]>', UNDEF(0x0), "<KR>Oh, Crow. You're still such a kid.", UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<KR>We're both adults now. Shouldn't we act a little more", UNDEF(0x0), INT(10), UNDEF(0x0), 'our—', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2849998474121094), UNDEF(0x0), FLOAT(1.550999641418457), UNDEF(0x0), FLOAT(28.422996520996094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.923999786376953), UNDEF(0x0), FLOAT(-178.34796142578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9089999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3809995651245117), UNDEF(0x0), FLOAT(1.550999641418457), UNDEF(0x0), FLOAT(28.406997680664062), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), 'JUST KIDDING.', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.305999755859375), UNDEF(0x0), FLOAT(1.550999641418457), UNDEF(0x0), FLOAT(27.125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.827999114990234), UNDEF(0x0), FLOAT(-178.8079833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.00600004196167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2339997291564941), UNDEF(0x0), FLOAT(1.550999641418457), UNDEF(0x0), FLOAT(27.12299346923828), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_4#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "I ain't fallin' for that!", UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(41495), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5260000228881836), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(30.66399383544922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.229999542236328), UNDEF(0x0), FLOAT(177.510986328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.9720001220703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.971999168395996), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55285', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(3.464999198913574), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(55.09199523925781), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(1.1649999618530273), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(53.938995361328125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.33799934387207), UNDEF(0x0), FLOAT(1.3189997673034668), UNDEF(0x0), FLOAT(25.888999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.312999725341797), UNDEF(0x0), FLOAT(-16.224998474121094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6380000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.430999755859375), UNDEF(0x0), FLOAT(1.3399996757507324), UNDEF(0x0), FLOAT(25.90899658203125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.440000057220459), UNDEF(0x0), FLOAT(-7.68699836730957), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6380000114440918), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.637998580932617), UNDEF(0x0), FLOAT(1.1669998168945312), UNDEF(0x0), FLOAT(26.063995361328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.282997131347656), UNDEF(0x0), FLOAT(-158.80596923828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0390000343322754), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Huh?! G-Guys, wait for me!', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(42171), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_20_00_01

    CallFunction("EVENT_BEGIN", [INT(3321)])
    CallFunction("camera_lookat", [FLOAT(2.2950000762939453), FLOAT(0.8190000057220459), FLOAT(6.642999649047852), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6440000534057617), FLOAT(139.0169677734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.493000030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vbike011', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'veh5001_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vbike040', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("MoveCar_L3110", [])
    CallFunction("CHR_DISABLE", [INT(40866)])
    CallFunction("CHR_DISABLE", [INT(40867)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(20), INT(40551), '', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40551), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(22), INT(40552), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40552), INT(2), 'AniRun'])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(169), INT(40553), '', 'AniEvRideScooterRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(40553), INT(2), 'AniRun'])
    Command("SetAnimation", [INT(40552), INT(2), 'AniLightOn'])
    CallFunction("chr_play_animeclip", [INT(40551), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'walk', INT(0), INT(1), INT(0)])
    CallFunction("chr_set_flag", [INT(20), INT(16)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("chr_set_flag", [INT(169), INT(16)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(3.464999198913574), FLOAT(0.0), FLOAT(1.1529998779296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(1.1649999618530273), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(5.6829986572265625), FLOAT(0.0), FLOAT(-1.359999656677246), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(3.464999198913574), FLOAT(0.0), FLOAT(28.51099395751953), multiply(FLOAT(1.0), INT(5)), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(40552), FLOAT(1.1649999618530273), FLOAT(0.0), FLOAT(27.357994079589844), multiply(FLOAT(1.0), INT(5)), INT(0), INT(0)])
    CallFunction("chr_move_to", [INT(40553), FLOAT(5.6829986572265625), FLOAT(0.0), FLOAT(25.99799346923828), multiply(FLOAT(1.0), INT(5)), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(0.7079999446868896), FLOAT(0.8669998645782471), FLOAT(13.657997131347656), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.9259998798370361), FLOAT(7.841999053955078), FLOAT(-0.0), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.0989990234375), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-4.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(36700)])
    CallFunction("sound_play_se", [INT(40171), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-8.0), INT(2)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_wait_move", [INT(40551)])
    CallFunction("chr_wait_move", [INT(40552)])
    CallFunction("chr_wait_move", [INT(40553)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-4.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.4589996337890625), FLOAT(1.2729997634887695), FLOAT(29.259994506835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.68699836730957), FLOAT(-133.72698974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4730000495910645), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B[3]>', '<K>E aí, o que tá achando da Red Star?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B[7]>', 'Ouvi dizer que focaram pesado na velocidade, e dá pra ver.', INT(10), 'É como se eu estivesse cortando o vento.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_0#M_A#B_0>', 'Também é muito bom dirigir numa estrada', INT(10), 'tão longa e bem conservada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E[1]#M_4#B_0>', '<K>As estradas da República são tapetes, dá vontade', INT(10), 'de pisar fundo mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9240000247955322), FLOAT(1.4179997444152832), FLOAT(27.177993774414062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.808998107910156), FLOAT(-148.177001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.170999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(22), '<#E_0#M_0#B[3]>', 'Mas a minha ETWS não fica pra trás, não.', INT(10), 'Quer tirar um racha?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_8#M_2#B[7]>', '<KR>Ah, Crow. Você ainda é tão moleque.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_2#B_0>', '<KR>Nós dois já somos adultos. Não devíamos agir mais', INT(10), 'como a nossa—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.2849998474121094), FLOAT(1.550999641418457), FLOAT(28.422996520996094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.923999786376953), FLOAT(-178.34796142578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9089999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.3809995651245117), FLOAT(1.550999641418457), FLOAT(28.406997680664062), INT(1), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_4#B_0>', 'TÔ BRINCANDO.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.305999755859375), FLOAT(1.550999641418457), FLOAT(27.125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.827999114990234), FLOAT(-178.8079833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.00600004196167), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.2339997291564941), FLOAT(1.550999641418457), FLOAT(27.12299346923828), INT(1), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(22), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(22), '#E_2#M_4#B[3]'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_4#B_0>', 'Não caio nessa não!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42066), INT(3)])
    CallFunction("sound_play_se", [INT(41495), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42171), FLOAT(-4.0), INT(3), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.5260000228881836), FLOAT(1.0069999694824219), FLOAT(30.66399383544922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.229999542236328), FLOAT(177.510986328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.9720001220703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.971999168395996), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(20), '#E_2#M_4#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_4#B_0'])
    CallFunction("chr_face", [INT(169), '#E_4#M_2#B_0'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEv55285'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEv55285'])
    CallFunction("chr_move_to", [INT(40551), FLOAT(3.464999198913574), FLOAT(0.0), FLOAT(55.09199523925781), multiply(FLOAT(1.0), INT(5)), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(40552), FLOAT(1.1649999618530273), FLOAT(0.0), FLOAT(53.938995361328125), multiply(FLOAT(1.0), INT(5)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("camera_lookat", [FLOAT(5.33799934387207), FLOAT(1.3189997673034668), FLOAT(25.888999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.312999725341797), FLOAT(-16.224998474121094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6380000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.430999755859375), FLOAT(1.3399996757507324), FLOAT(25.90899658203125), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.440000057220459), FLOAT(-7.68699836730957), FLOAT(-0.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6380000114440918), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.637998580932617), FLOAT(1.1669998168945312), FLOAT(26.063995361328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.282997131347656), FLOAT(-158.80596923828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0390000343322754), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B_0>', 'Hã?! G-Galera, me esperem!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42171), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x4ae8
    set_current_function("CN_20_00_01_END")
    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_20_00_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()