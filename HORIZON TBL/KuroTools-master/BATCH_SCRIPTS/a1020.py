from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1020",
	varin= [['lastMenuSel', UNDEF(0x0)],['oldAsset', UNDEF(0x1)],['lastDadaChr', UNDEF(0x1)]],
	varout= [],
    )
    add_function(
	name= "BtlWait",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(-1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0421",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0426",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0513",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0518",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0518_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0520",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0525",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0525_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0525_3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0526",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0531",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0531_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0602",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0602_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0617",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0617_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0617_3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0622",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0622_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0628",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0707",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0727",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlayMotion",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa)],
	output_args = [INT(0), INT(0), '', '', '', '', '', '', '', ''],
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
	name= "PlayHanyo",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv46026",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv55020",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv55185",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv55185_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv55195",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv75540Detach",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv75540Release",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv82170",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv88030",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestKaiwa",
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
	name= "TKFront",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMouth",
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
	name= "chr5115weapon",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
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
	name= "chr_attach_set_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_info",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_animeclip_by_anifunc",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "chr_set_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "debug_pause",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "debug_wait",
	input_args  = [],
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
	name= "event_maya_scene_attach_camera",
	input_args  = [UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_detach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_load_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_release",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_set_origin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_wait_animeclip",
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
	name= "menu_get_cursor_pos",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "menu_set_cursor_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "motionTest",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "motionTestHan",
	input_args  = [UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0xa)],
	output_args = [INT(0), INT(0), INT(0), INT(0), '', ''],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "poseTest",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(0), INT(0), INT(1), INT(-1), INT(0), ''],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "poseTest2",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(-1)],
	b0= 0x0,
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
	name= "wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_f",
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
#original file addr: 0x1212c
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
#original file addr: 0x12142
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
#original file addr: 0x12158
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
#original file addr: 0x1216e
    set_current_function("wait_f")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_f

    Command("Cmd_system_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12184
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
#original file addr: 0x121ae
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
#original file addr: 0x121c9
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
#original file addr: 0x121e4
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
#original file addr: 0x1220e
    set_current_function("chr_wait_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip_frame

    Command("Cmd_characters_1A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1222e
    set_current_function("chr_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_speed

    Command("Cmd_characters_1B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1224e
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
#original file addr: 0x1227d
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
#original file addr: 0x122ac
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
#original file addr: 0x122d1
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
#original file addr: 0x122f6
    set_current_function("event_maya_scene_load_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_load_animeclip

    Command("Cmd_event_02", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12316
    set_current_function("event_maya_scene_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_release

    Command("Cmd_event_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1232c
    set_current_function("event_maya_scene_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_play_animeclip

    Command("Cmd_event_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12347
    set_current_function("event_maya_scene_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_wait_animeclip

    Command("Cmd_event_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1235d
    set_current_function("event_maya_scene_set_origin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_origin

    Command("Cmd_event_06", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1238c
    set_current_function("event_maya_scene_attach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_camera

    Command("Cmd_event_09", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x123ac
    set_current_function("event_maya_scene_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_chr

    Command("Cmd_event_0B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x123cc
    set_current_function("event_maya_scene_detach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_detach_chr

    Command("Cmd_event_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x123e7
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
#original file addr: 0x123f4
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
#original file addr: 0x1240a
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
#original file addr: 0x12417
    set_current_function("debug_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

#Instructions debug_wait

    Command("Cmd_unknown_4_06", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12424
    set_current_function("debug_pause")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

#Instructions debug_pause

    Command("Cmd_unknown_4_07", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12431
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
#original file addr: 0x12447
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
#original file addr: 0x1246c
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
#original file addr: 0x12482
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
#original file addr: 0x12499
    set_current_function("chr_load_animeclip_by_anifunc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions chr_load_animeclip_by_anifunc

    Command("Cmd_characters_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x124ba
    set_current_function("chr_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame

    Command("Cmd_characters_27", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x124da
    set_current_function("chr_attach_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(81), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_animeclip_frame

    Command("Cmd_characters_51", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x124ff
    set_current_function("chr_attach_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(84), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_animeclip_speed

    Command("Cmd_characters_54", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12524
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
#original file addr: 0x1253f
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
#original file addr: 0x1255a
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
#original file addr: 0x12589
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
#original file addr: 0x125c2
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
#original file addr: 0x125f6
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
#original file addr: 0x12620
    set_current_function("TALK_END")
    add_struct(
	id = 71,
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
#original file addr: 0x12669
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
#original file addr: 0x12672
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
#original file addr: 0x12697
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
#original file addr: 0x126b7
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
#original file addr: 0x126e1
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
#original file addr: 0x126f7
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
#original file addr: 0x12709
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
#original file addr: 0x1271b
    set_current_function("menu_set_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_set_cursor_pos

    Command("Cmd_menu_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12736
    set_current_function("menu_get_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_get_cursor_pos

    Command("Cmd_menu_08", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12748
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
#original file addr: 0x1276d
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
#original file addr: 0x1279c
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
#original file addr: 0x127f3
    set_current_function("Init")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1020', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_a1020'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12811
    set_current_function("Reinit")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1020.TKFront', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0334', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0334', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'chr0334', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '田中真人部屋です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(10), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1020.TKFront'])
    CallFunction("chr_create", [add(INT(40004), INT(1)), 'chr0334', '', INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [add(INT(40004), INT(1)), 'AniEvBtlWait'])
    CallFunction("chr_set_pos", [add(INT(40004), INT(1)), INT(10), INT(0), INT(10), INT(180)])
    Command("SetAnimation", [add(INT(40004), INT(1)), INT(2), 'AniEvBtlWait', FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_create", [add(INT(40004), INT(2)), 'chr0334', '', INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [add(INT(40004), INT(2)), 'AniEvBtlWait'])
    CallFunction("chr_set_pos", [add(INT(40004), INT(2)), INT(12), INT(0), INT(10), INT(180)])
    Command("SetAnimation", [add(INT(40004), INT(2)), INT(2), 'AniEvBtlWait', FLOAT(0.0), FLOAT(1.0), INT(512)])
    CallFunction("chr_create", [add(INT(40004), INT(3)), 'chr0334', '', INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [add(INT(40004), INT(3)), 'AniEvBtlWait'])
    CallFunction("chr_set_pos", [add(INT(40004), INT(3)), INT(14), INT(0), INT(10), INT(180)])
    Command("SetAnimation", [add(INT(40004), INT(3)), INT(2), 'AniEvBtlWait', FLOAT(0.0), FLOAT(1.0), INT(1024)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12ae6
    set_current_function("TKFront")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'general-purpose acting dump', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Weapon detach', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'MayaEvent test_Detouch', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'MayaEvent Testing_Release', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 02', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 02', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Lip Synchronization Test', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sitting in a car, playing with a cuttle computer', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for April 21', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for April 26', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'For Dada Sink 05/13/13', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 18', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'whale watching', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for May 18_2', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 20', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 25', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for May 25_2', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for May 25_3', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 26', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 31', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for May 31_2', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Car driving window open', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 02_2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 17', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Ashen uses the art of magic.', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 17_2', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 17_3', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 22', UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 22_2', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 28', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for July 07', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for July 27', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Two-person motorcycle test', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Marielle's hat is grounded.", UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Generic Acting Conversation Sample Test', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Nina's Passenger Seat Test", UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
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
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TKFront

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_40")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'despejo de atuação de uso geral', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Desacoplar arma', INT(1)])
    CallFunction("menu_additem", [INT(0), 'MayaEvent test_Detouch', INT(2)])
    CallFunction("menu_additem", [INT(0), 'MayaEvent Testing_Release', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 02 de Junho', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 02 de Junho', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Teste de Sincronia Labial', INT(6)])
    CallFunction("menu_additem", [INT(0), 'sentado num carro, brincando com um computador cuttle', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 21 de Abril', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 26 de Abril', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Para Sinc. de Dados 13/05/13', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 18 de Maio', INT(11)])
    CallFunction("menu_additem", [INT(0), 'observação de baleias', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Dada sink for May 18_2', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 20 de Maio', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 25 de Maio', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Dada sink for May 25_2', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Dada sink for May 25_3', INT(17)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 26 de Maio', INT(18)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 31 de Maio', INT(19)])
    CallFunction("menu_additem", [INT(0), 'Dada sink for May 31_2', INT(20)])
    CallFunction("menu_additem", [INT(0), 'Janela de direção do carro aberta', INT(21)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink for June 02_2', INT(22)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 17 de Junho', INT(23)])
    CallFunction("menu_additem", [INT(0), 'Ashen usa a arte da magia.', INT(24)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink for June 17_2', INT(25)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink for June 17_3', INT(26)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 22 de Junho', INT(27)])
    CallFunction("menu_additem", [INT(0), 'Dada sink for June 22_2', INT(28)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 28 de Junho', INT(29)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 07 de Julho', INT(30)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 27 de Julho', INT(31)])
    CallFunction("menu_additem", [INT(0), 'Teste de moto para duas pessoas', INT(32)])
    CallFunction("menu_additem", [INT(0), 'O chapéu da Marielle está no chão.', INT(33)])
    CallFunction("menu_additem", [INT(0), 'Teste de Amostra de Conversa de Atuação Genérica', INT(34)])
    CallFunction("menu_additem", [INT(0), 'Teste do Banco do Passageiro da Nina', INT(35)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(0)])
    CallFunction("menu_open", [INT(0), INT(800), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    JUMP('Loc_2')

    Label("Loc_3")

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", LoadVar("VAR_1"))
    STORE32(0)
    JumpWhenFalse("Loc_4", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("PlayHanyo", [])

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_0"), INT(1)))
    Command("SetAnimation", [INT(65533), INT(2), 'AniDetachWeapon', FLOAT(0.0)])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("PlayTestEv75540Detach", [])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("PlayTestEv75540Release", [])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("DadaPlay0602", [])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("TestMouth", [])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_0"), INT(7)))
    CallFunction("PlayTestEv55185", [])

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_0"), INT(8)))
    CallFunction("DadaPlay0421", [])

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("VAR_0"), INT(9)))
    CallFunction("DadaPlay0426", [])

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_0"), INT(10)))
    CallFunction("DadaPlay0513", [])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_0"), INT(11)))
    CallFunction("DadaPlay0518", [])

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_0"), INT(12)))
    CallFunction("PlayTestEv55195", [])

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_0"), INT(13)))
    CallFunction("DadaPlay0518_2", [])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_0"), INT(14)))
    CallFunction("DadaPlay0520", [])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_0"), INT(15)))
    CallFunction("DadaPlay0525", [])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_0"), INT(16)))
    CallFunction("DadaPlay0525_2", [])

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("VAR_0"), INT(17)))
    CallFunction("DadaPlay0525_3", [])

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("VAR_0"), INT(18)))
    CallFunction("DadaPlay0526", [])

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("VAR_0"), INT(19)))
    CallFunction("DadaPlay0531", [])

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("VAR_0"), INT(20)))
    CallFunction("DadaPlay0531_2", [])

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("VAR_0"), INT(21)))
    CallFunction("PlayTestEv55185_2", [])

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("VAR_0"), INT(22)))
    CallFunction("DadaPlay0602_2", [])

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("VAR_0"), INT(23)))
    CallFunction("DadaPlay0617", [])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_0"), INT(24)))
    CallFunction("PlayTestEv46026", [])

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("VAR_0"), INT(25)))
    CallFunction("DadaPlay0617_2", [])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("VAR_0"), INT(26)))
    CallFunction("DadaPlay0617_3", [])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("VAR_0"), INT(27)))
    CallFunction("DadaPlay0622", [])

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_0"), INT(28)))
    CallFunction("DadaPlay0622_2", [])

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("VAR_0"), INT(29)))
    CallFunction("DadaPlay0628", [])

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("VAR_0"), INT(30)))
    CallFunction("DadaPlay0707", [])

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("VAR_0"), INT(31)))
    CallFunction("DadaPlay0727", [])

    Label("Loc_34")

    JumpWhenFalse("Loc_35", equal(LoadVar("VAR_0"), INT(32)))
    CallFunction("PlayTestEv82170", [])

    Label("Loc_35")

    JumpWhenFalse("Loc_36", equal(LoadVar("VAR_0"), INT(33)))
    CallFunction("PlayTestEv88030", [])

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("VAR_0"), INT(34)))
    CallFunction("PlayTestKaiwa", [])

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("VAR_0"), INT(35)))
    CallFunction("PlayTestEv55020", [])

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("VAR_2"), INT(0)))
    POP(4)
    JUMP('Loc_2')

    Label("Loc_39")

    POP(4)
    JUMP('Loc_40')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x13571
    set_current_function("motionTest")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E_0#B_0#M_0>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions motionTest

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(1)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(2)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(3)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("chr_set_pos", [INT(65533), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    JumpWhenFalse("Loc_41", nonequal(Load32(1), LoadVar("PARAM_2")))
    CallFunction("chr_release", [INT(40001)])
    CallFunction("chr_create", [INT(40001), LoadVar("PARAM_2"), '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40001), INT(256)])
    CallFunction("chr_set_pos", [INT(40001), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])

    Label("Loc_41")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    STORE32(1)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40001), LoadVar("PARAM_1")])
    Command("SetAnimation", [INT(40001), INT(2), LoadVar("PARAM_1"), INT(-1), INT(1), LoadVar("PARAM_0")])
    Command("Cmd_text_00", [INT(40001), '<#E_0#B_0#M_0>', LoadVar("PARAM_1")])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x137c5
    set_current_function("poseTest")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'FootIKOff', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number01', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number02', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number03', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number04', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number05', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number06', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number07', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number08', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number09', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number10', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number11', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number12', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number13', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number14', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number15', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number16', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions poseTest

    AssignVar("VAR_10", UNDEF(0x0))
    AssignVar("VAR_11", INT(0))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")

    Label("Loc_65")

    JumpWhenFalse("Loc_42", lowerthan(LoadVar("VAR_10"), LoadVar("PARAM_6")))
    AssignVar("VAR_11", UNDEF(0x0))
    AssignVar("VAR_12", add(LoadVar("PARAM_9"), LoadVar("VAR_10")))
    SetVarToAnotherVarValue("VAR_11", input="VAR_12")
    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [LoadVar("VAR_11"), LoadVar("PARAM_8"), '', INT(0)])
    JUMP('Loc_44')

    Label("Loc_43")

    CallFunction("chr_create", [LoadVar("VAR_11"), '', LoadVar("PARAM_0"), INT(0)])

    Label("Loc_44")

    CallFunction("chr_reset_flag", [LoadVar("VAR_11"), INT(256)])
    Command("SetAnimation", [LoadVar("VAR_11"), INT(2), 'FootIKOff', FLOAT(0.0)])
    AssignVar("VAR_12", UNDEF(0x0))
    AssignVar("VAR_13", INT(0))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    JumpWhenFalse("Loc_45", equal(LoadVar("VAR_10"), subtract(LoadVar("PARAM_2"), INT(1))))
    AssignVar("VAR_13", INT(1))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")

    Label("Loc_45")

    CallFunction("chr_set_pos", [LoadVar("VAR_11"), add(add(INT(-10), multiply(LoadVar("VAR_10"), INT(2))), LoadVar("PARAM_5")), INT(0), add(add(INT(-4), LoadVar("VAR_12")), LoadVar("PARAM_4")), INT(0)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_11"), LoadVar("PARAM_7"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [LoadVar("VAR_11"), add(LoadVar("VAR_10"), LoadVar("PARAM_1")), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_11"), INT(0), INT(0)])
    JumpWhenFalse("Loc_46", equal(LoadVar("VAR_10"), INT(0)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number01', INT(0)])

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("VAR_10"), INT(1)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number02', INT(0)])

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("VAR_10"), INT(2)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number03', INT(0)])

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_10"), INT(3)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number04', INT(0)])

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("VAR_10"), INT(4)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number05', INT(0)])

    Label("Loc_50")

    JumpWhenFalse("Loc_51", equal(LoadVar("VAR_10"), INT(5)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number06', INT(0)])

    Label("Loc_51")

    JumpWhenFalse("Loc_52", equal(LoadVar("VAR_10"), INT(6)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number07', INT(0)])

    Label("Loc_52")

    JumpWhenFalse("Loc_53", equal(LoadVar("VAR_10"), INT(7)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number08', INT(0)])

    Label("Loc_53")

    JumpWhenFalse("Loc_54", equal(LoadVar("VAR_10"), INT(8)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number09', INT(0)])

    Label("Loc_54")

    JumpWhenFalse("Loc_55", equal(LoadVar("VAR_10"), INT(9)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number10', INT(0)])

    Label("Loc_55")

    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_10"), INT(10)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number11', INT(0)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", equal(LoadVar("VAR_10"), INT(11)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number12', INT(0)])

    Label("Loc_57")

    JumpWhenFalse("Loc_58", equal(LoadVar("VAR_10"), INT(12)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number13', INT(0)])

    Label("Loc_58")

    JumpWhenFalse("Loc_59", equal(LoadVar("VAR_10"), INT(13)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number14', INT(0)])

    Label("Loc_59")

    JumpWhenFalse("Loc_60", equal(LoadVar("VAR_10"), INT(14)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number15', INT(0)])

    Label("Loc_60")

    JumpWhenFalse("Loc_61", equal(LoadVar("VAR_10"), INT(15)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number16', INT(0)])

    Label("Loc_61")

    JumpWhenFalse("Loc_62", lowerthan(LoadVar("VAR_10"), INT(16)))
    CallFunction("effect_play", [LoadVar("VAR_11"), INT(5030), INT(16), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("VAR_11"), INT(16), LoadVar("VAR_11"), INT(0), FLOAT(2.299999237060547), INT(0), INT(0), INT(0), INT(0), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), '', INT(3)])

    Label("Loc_62")

    JumpWhenFalse("Loc_63", equal(LoadVar("PARAM_3"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_11"), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    JUMP('Loc_64')

    Label("Loc_63")

    JumpWhenFalse("Loc_64", equal(LoadVar("PARAM_3"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_11"), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_64")

    AssignVar("VAR_13", add(LoadVar("VAR_10"), INT(1)))
    SetVarToAnotherVarValue("VAR_10", input="VAR_13")
    POP(8)
    JUMP('Loc_65')

    Label("Loc_42")

    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13e19
    set_current_function("poseTest2")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions poseTest2

    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", INT(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")

    Label("Loc_69")

    JumpWhenFalse("Loc_66", lowerthan(LoadVar("VAR_7"), LoadVar("PARAM_3")))
    CallFunction("chr_create", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), LoadVar("PARAM_5"), '', INT(0)])
    CallFunction("chr_reset_flag", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(256)])
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    JumpWhenFalse("Loc_67", equal(LoadVar("VAR_7"), LoadVar("PARAM_0")))
    AssignVar("VAR_9", INT(1))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")

    Label("Loc_67")

    CallFunction("chr_set_pos", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), add(add(INT(-10), multiply(LoadVar("VAR_7"), INT(2))), LoadVar("PARAM_2")), INT(0), add(INT(-4), LoadVar("VAR_8")), INT(0)])
    CallFunction("chr_play_animeclip", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), LoadVar("PARAM_4"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), LoadVar("VAR_7"), INT(0)])
    CallFunction("chr_set_animeclip_speed", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(0), INT(0)])
    JumpWhenFalse("Loc_68", LoadVar("PARAM_1"))
    Command("SetAnimation", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(2), 'AniAttachWeapon', FLOAT(0.0)])

    Label("Loc_68")

    AssignVar("VAR_9", add(LoadVar("VAR_7"), INT(1)))
    SetVarToAnotherVarValue("VAR_7", input="VAR_9")
    POP(4)
    JUMP('Loc_69')

    Label("Loc_66")

    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13fc8
    set_current_function("chr5115weapon")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions chr5115weapon

    CallFunction("chr_attach_set_animeclip_frame", [add(add(INT(40004), INT(60)), LoadVar("PARAM_0")), INT(10), LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_attach_set_animeclip_speed", [add(add(INT(40004), INT(60)), LoadVar("PARAM_0")), INT(10), INT(0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1403a
    set_current_function("BtlWait")
    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions BtlWait

    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", INT(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")

    Label("Loc_74")

    JumpWhenFalse("Loc_70", lowerthan(LoadVar("VAR_7"), LoadVar("PARAM_3")))
    CallFunction("chr_create", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), LoadVar("PARAM_5"), '', INT(0)])
    CallFunction("chr_reset_flag", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(256)])
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", INT(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_7"), LoadVar("PARAM_0")))
    AssignVar("VAR_9", INT(1))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")

    Label("Loc_71")

    CallFunction("chr_set_pos", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), add(add(INT(-10), multiply(LoadVar("VAR_7"), INT(2))), LoadVar("PARAM_2")), INT(0), add(INT(-4), LoadVar("VAR_8")), INT(0)])
    CallFunction("chr_play_animeclip", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), LoadVar("PARAM_4"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), LoadVar("VAR_7"), INT(0)])
    CallFunction("chr_set_animeclip_speed", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(0), INT(0)])
    JumpWhenFalse("Loc_72", LoadVar("PARAM_1"))
    Command("SetAnimation", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    JUMP('Loc_73')

    Label("Loc_72")

    Command("SetAnimation", [add(LoadVar("PARAM_6"), LoadVar("VAR_7")), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_73")

    AssignVar("VAR_9", add(LoadVar("VAR_7"), INT(1)))
    SetVarToAnotherVarValue("VAR_7", input="VAR_9")
    POP(4)
    JUMP('Loc_74')

    Label("Loc_70")

    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14211
    set_current_function("motionTestHan")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions motionTestHan

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_7", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(1)])
    AssignVar("VAR_8", LoadResult(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    AssignVar("VAR_8", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(2)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    AssignVar("VAR_9", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(3)])
    AssignVar("VAR_10", LoadResult(0))
    SetVarToAnotherVarValue("VAR_9", input="VAR_10")
    CallFunction("chr_set_pos", [INT(65533), add(LoadVar("VAR_7"), FLOAT(5.5)), LoadVar("VAR_8"), LoadVar("VAR_9"), INT(180)])
    JumpWhenFalse("Loc_75", LoadVar("PARAM_4"))
    AssignVar("VAR_10", 'create chr')
    POP2(1)
    CallFunction("chr_release", [INT(40001)])
    CallFunction("chr_create", [INT(40001), 'chr0000', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40001), INT(256)])
    CallFunction("chr_set_pos", [INT(40001), add(LoadVar("VAR_7"), INT(5)), LoadVar("VAR_8"), LoadVar("VAR_9"), INT(180)])
    CallFunction("chr_release", [INT(40005)])
    CallFunction("chr_create", [INT(40005), 'chr5112', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40005), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40005), INT(256)])
    CallFunction("chr_set_pos", [INT(40005), add(LoadVar("VAR_7"), INT(6)), LoadVar("VAR_8"), LoadVar("VAR_9"), INT(180)])

    Label("Loc_75")

    AssignVar("VAR_10", LoadVar("PARAM_6"))
    AssignVar("VAR_11", ' ')
    AssignVar("VAR_12", LoadVar("PARAM_3"))
    POP2(3)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_76", and_(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [INT(40001), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(40005), INT(2), 'AniEvWait', INT(0)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_76")

    JumpWhenFalse("Loc_77", and_(LoadVar("PARAM_2"), INT(2)))
    Command("SetAnimation", [INT(40001), INT(2), 'AniEvSitWait', INT(0)])
    Command("SetAnimation", [INT(40005), INT(2), 'AniEvSitWait', INT(0)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_77")

    JumpWhenFalse("Loc_78", and_(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(40001), INT(2), LoadVar("PARAM_1")])
    Command("SetAnimation", [INT(40005), INT(2), LoadVar("PARAM_1")])

    Label("Loc_78")

    JumpWhenFalse("Loc_79", and_(LoadVar("PARAM_2"), INT(8)))
    Command("SetAnimation", [INT(40001), INT(2), LoadVar("PARAM_1"), INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [INT(40005), INT(2), LoadVar("PARAM_1"), INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_79")

    CallFunction("chr_load_animeclip_by_anifunc", [INT(40001), LoadVar("PARAM_6")])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40005), LoadVar("PARAM_6")])
    Command("SetAnimation", [INT(40001), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), or1(LoadVar("PARAM_5"), INT(1))])
    Command("SetAnimation", [INT(40005), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), or1(LoadVar("PARAM_5"), INT(1))])
    AssignVar("VAR_10", UNDEF(0x0))
    AssignVar("VAR_11", INT(0))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Próximo', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Novamente', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Fim', INT(3)])
    CallFunction("menu_open", [INT(0), INT(0), INT(800), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_11", LoadResult(0))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_80", LoadResult(0))
    AssignVar("VAR_11", INT(3))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")

    Label("Loc_80")

    JumpWhenFalse("Loc_81", and_(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(40001), INT(2), LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(40005), INT(2), LoadVar("PARAM_0")])

    Label("Loc_81")

    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    AssignVar("VAR_11", LoadVar("VAR_10"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14814
    set_current_function("PlayHanyo")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.559999465942383), UNDEF(0x0), FLOAT(1.1180000305175781), UNDEF(0x0), FLOAT(8.48699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.02799999713897705), UNDEF(0x0), FLOAT(0.6789999008178711), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.244998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvUdegumiFSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvWatasuSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvWatasuKamiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvYareyareSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvYarukiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvToridasiKamiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvUdegumiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.559999465942383), UNDEF(0x0), FLOAT(1.1180000305175781), UNDEF(0x0), FLOAT(8.48699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.02799999713897705), UNDEF(0x0), FLOAT(0.6789999008178711), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.244998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvUdegumiFSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvWatasuSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvWatasuKamiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvYareyareSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvYarukiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvToridasiKamiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvSitZimen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AniEvUdegumiSit', UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions PlayHanyo

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(5.559999465942383), FLOAT(1.1180000305175781), FLOAT(8.48699951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.02799999713897705), FLOAT(0.6789999008178711), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.244998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.0), INT(0), INT(3), INT(-1)])

    Label("Loc_101")

    JumpWhenFalse("Loc_82", lowerthan(LoadVar("VAR_0"), INT(300)))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_83", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_83")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_84", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvUdegumiFSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_84")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_85", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_85")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvWatasuSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_86")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_87", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_87")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_88", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvWatasuKamiSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_88")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_89", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_89")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_90", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvYareyareSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_90")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_91", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_91")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_92", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvYarukiSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_92")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_93", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_93")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_94", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvToridasiKamiSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_94")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_95", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvSitZimen', INT(0), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(1), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_95")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_96", equal(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("motionTestHan", ['AniEvUdegumiSit', INT(16), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0), '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_96")

    AssignVar("VAR_4", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    JumpWhenFalse("Loc_97", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_2")))
    AssignVar("VAR_4", INT(16))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_97")

    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    JumpWhenFalse("Loc_98", equal(LoadVar("VAR_3"), INT(0)))
    AssignVar("VAR_4", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    JUMP('Loc_99')

    Label("Loc_98")

    JumpWhenFalse("Loc_100", equal(LoadVar("VAR_3"), INT(1)))
    JUMP('Loc_101')
    JUMP('Loc_99')

    Label("Loc_100")

    JumpWhenFalse("Loc_102", equal(LoadVar("VAR_3"), INT(2)))
    JumpWhenFalse("Loc_103", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_4", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")

    Label("Loc_103")

    JUMP('Loc_99')

    Label("Loc_102")

    JUMP('Loc_82')

    Label("Loc_99")

    JUMP('Loc_101')

    Label("Loc_82")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0x14f19
    set_current_function("PlayTestEv75540Detach")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv75540Detach

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("wait_f", [INT(60)])
    CallFunction("event_maya_scene_detach_chr", [LoadVar("VAR_1"), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_pause", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x151ee
    set_current_function("PlayTestEv75540Release")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), FLOAT(0.008579999208450317), UNDEF(0x0), FLOAT(1.0895895957946777), UNDEF(0x0), FLOAT(0.38538992404937744), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.4616498947143555), UNDEF(0x0), FLOAT(288.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.457088470458984), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.799072265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), FLOAT(0.008579999208450317), UNDEF(0x0), FLOAT(1.0895895957946777), UNDEF(0x0), FLOAT(0.38538992404937744), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.4616498947143555), UNDEF(0x0), FLOAT(288.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.457088470458984), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.799072265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv75540Release

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("camera_lookat_chr2", [LoadVar("VAR_1"), '', FLOAT(0.008579999208450317), FLOAT(1.0895895957946777), FLOAT(0.38538992404937744), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [LoadVar("VAR_1"), FLOAT(-1.4616498947143555), FLOAT(288.199951171875), FLOAT(-0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.457088470458984), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(42.799072265625), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("wait_f", [INT(60)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("wait_f", [INT(30)])
    CallFunction("debug_pause", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1554c
    set_current_function("DadaPlayMotion")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions DadaPlayMotion

    CallFunction("chr_set_flag", [INT(65534), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), or1(INT(2), INT(4))])
    AssignVar("VAR_12", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_13", LoadResult(0))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    AssignVar("VAR_13", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_14", LoadResult(0))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")
    AssignVar("VAR_14", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_15", LoadResult(0))
    SetVarToAnotherVarValue("VAR_14", input="VAR_15")
    AssignVar("VAR_15", UNDEF(0x0))
    AssignVar("VAR_16", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_15", input="VAR_16")
    JumpWhenFalse("Loc_104", nonequal(Load32(2), LoadVar("PARAM_11")))
    JumpWhenFalse("Loc_105", nonequal(Load32(2), ''))
    CallFunction("chr_release", [LoadVar("VAR_15")])

    Label("Loc_105")

    CallFunction("chr_create", [LoadVar("VAR_15"), LoadVar("PARAM_11"), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_15"), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_15"), INT(256)])
    CallFunction("chr_set_pos", [LoadVar("VAR_15"), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])
    AssignVar("VAR_16", LoadVar("PARAM_11"))
    STORE32(2)

    Label("Loc_104")

    JumpWhenFalse("Loc_106", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(1)), LoadVar("PARAM_2"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(1)), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])

    Label("Loc_106")

    JumpWhenFalse("Loc_107", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(2)), LoadVar("PARAM_1"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(2)), LoadVar("VAR_12"), LoadVar("VAR_13"), subtract(LoadVar("VAR_14"), FLOAT(0.7999999523162842)), INT(0)])

    Label("Loc_107")

    JumpWhenFalse("Loc_108", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(3)), LoadVar("PARAM_0"), '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(3)), LoadVar("VAR_12"), add(LoadVar("VAR_13"), FLOAT(0.7799999713897705)), subtract(LoadVar("VAR_14"), FLOAT(0.44999992847442627)), INT(0)])

    Label("Loc_108")

    AssignVar("VAR_16", LoadVar("PARAM_10"))
    AssignVar("VAR_17", ' ')
    AssignVar("VAR_18", LoadVar("PARAM_8"))
    POP2(3)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_109", nonequal(LoadVar("PARAM_7"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_7")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_7"), INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_109")

    JumpWhenFalse("Loc_110", nonequal(LoadVar("PARAM_6"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_6")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), INT(1)])

    Label("Loc_110")

    JumpWhenFalse("Loc_111", nonequal(LoadVar("PARAM_4"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_4")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_4"), INT(-1), INT(1), INT(1)])

    Label("Loc_111")

    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_10")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_10"), INT(-1), INT(1), or1(LoadVar("PARAM_9"), INT(1))])
    AssignVar("VAR_16", UNDEF(0x0))
    AssignVar("VAR_17", INT(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Próximo', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Novamente', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Fim', INT(3)])
    CallFunction("menu_open", [INT(0), INT(0), INT(800), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_17", LoadResult(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_112", LoadResult(0))
    AssignVar("VAR_17", INT(3))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")

    Label("Loc_112")

    JumpWhenFalse("Loc_113", nonequal(LoadVar("PARAM_5"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_5")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_5")])

    Label("Loc_113")

    JumpWhenFalse("Loc_114", nonequal(LoadVar("PARAM_3"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_3")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_3")])

    Label("Loc_114")

    CallFunction("chr_reset_flag", [INT(65533), or1(INT(2), INT(4))])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    JumpWhenFalse("Loc_115", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(1))])

    Label("Loc_115")

    JumpWhenFalse("Loc_116", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(2))])

    Label("Loc_116")

    JumpWhenFalse("Loc_117", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(3))])

    Label("Loc_117")

    AssignVar("VAR_17", LoadVar("VAR_16"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15c5e
    set_current_function("DadaPlay0602")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : 一般女性 ： サァラの踊りループ2(chr5317 サァラ) Mixamo「Pagode」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv05001', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : 一般男性 ： 男性の踊り Mixamo「Dancing Runnig Man」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv05015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : 一般男性 ： アタッシュケース持ち待機(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv41500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : ヴァン ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : PUトラック ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : ヴァン ： 車の運転席から降りる Mixamo「Exiting Car」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : PUトラック ： 車の運転席から降りる Mixamo「Exiting Car」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : ヴァン ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : アーロン ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : キンケイド ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : リゼット ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : 一般男性 ： 車を運転している Mixamo「Driving」(chr0318 マクシム 他)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般女性 ： 車を運転している Mixamo「Driving」(ユニファ 他)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : PUトラック ： 車を運転している', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : ヴァン ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : アーロン ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : キンケイド ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : リゼット ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： 車のハンドルを握って停止中(chr0318 マクシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : 一般女性 ： 車のハンドルを握って停止中(chr5300 ナージェ)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : PUトラック ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : ヴァン ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : アーロン ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : カトル ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '25 : ベルガルド ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '26 : キンケイド ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '27 : アニエス ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '28 : リゼット ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '29 : 一般男性 ： 運転中の車のシートに座っている(chr0318 マクシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '30 : 一般女性 ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv55020_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '31 : PUトラック ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '32 : ヴァン ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '33 : アーロン ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '34 : カトル ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '35 : ベルガルド ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '36 : キンケイド ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '37 : アニエス ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '38 : リゼット ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '39 : 一般女性 ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv55025_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '40 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '41 : アサルトフレーム ： 超強化魔柱にレーザーバンカーで大打撃', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82125', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvRun', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '42 : アサルトフレーム ： 超強化魔柱をＡＦのパワーで強引にねじ伏せる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82130', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '43 : ヴァルター ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '44 : チンピラ（拳銃） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '45 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '46 : ベルガルド ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '47 : アサルトフレーム ： 座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEvSitDown', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '48 : アサルトフレーム ： 立ち上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEvStandUp', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '49 : 一般男性 ： 泣いている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleCrying', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '50 : 一般男性 ： リズムに乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleNorinori', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '51 : 一般男性 ： 腰が曲がった立ち', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOtosiyori', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '52 : 一般男性 ： 応援している1', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '53 : 一般男性 ： 応援している2', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '54 : 一般男性 ： 背伸び立ち(子供会話)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSenobi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '55 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '56 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '57 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '58 : 一般男性 ： 整備中2', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '59 : 一般男性 ： 整備中3', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '60 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : 一般女性 ： サァラの踊りループ2(chr5317 サァラ) Mixamo「Pagode」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv05001', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : 一般男性 ： 男性の踊り Mixamo「Dancing Runnig Man」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv05015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : 一般男性 ： アタッシュケース持ち待機(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv41500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : ヴァン ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : PUトラック ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : ヴァン ： 車の運転席から降りる Mixamo「Exiting Car」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : PUトラック ： 車の運転席から降りる Mixamo「Exiting Car」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : ヴァン ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : アーロン ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : キンケイド ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : リゼット ： 車を運転している Mixamo「Driving」', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : 一般男性 ： 車を運転している Mixamo「Driving」(chr0318 マクシム 他)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般女性 ： 車を運転している Mixamo「Driving」(ユニファ 他)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : PUトラック ： 車を運転している', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : ヴァン ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : アーロン ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : キンケイド ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : リゼット ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： 車のハンドルを握って停止中(chr0318 マクシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : 一般女性 ： 車のハンドルを握って停止中(chr5300 ナージェ)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : PUトラック ： 車のハンドルを握って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : ヴァン ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : アーロン ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : カトル ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '25 : ベルガルド ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '26 : キンケイド ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '27 : アニエス ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '28 : リゼット ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '29 : 一般男性 ： 運転中の車のシートに座っている(chr0318 マクシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '30 : 一般女性 ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv55020_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '31 : PUトラック ： 運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['veh0000', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '32 : ヴァン ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '33 : アーロン ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '34 : カトル ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '35 : ベルガルド ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '36 : キンケイド ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '37 : アニエス ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '38 : リゼット ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '39 : 一般女性 ： 停止中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv55025_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '40 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '41 : アサルトフレーム ： 超強化魔柱にレーザーバンカーで大打撃', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82125', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvRun', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '42 : アサルトフレーム ： 超強化魔柱をＡＦのパワーで強引にねじ伏せる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82130', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '43 : ヴァルター ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '44 : チンピラ（拳銃） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '45 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '46 : ベルガルド ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '47 : アサルトフレーム ： 座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEvSitDown', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '48 : アサルトフレーム ： 立ち上がる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEvStandUp', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '49 : 一般男性 ： 泣いている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleCrying', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '50 : 一般男性 ： リズムに乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleNorinori', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '51 : 一般男性 ： 腰が曲がった立ち', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOtosiyori', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '52 : 一般男性 ： 応援している1', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '53 : 一般男性 ： 応援している2', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '54 : 一般男性 ： 背伸び立ち(子供会話)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSenobi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '55 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '56 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '57 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '58 : 一般男性 ： 整備中2', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '59 : 一般男性 ： 整備中3', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '60 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0602

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_184")

    JumpWhenFalse("Loc_118", lowerthan(LoadVar("VAR_0"), INT(61)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_119", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['0 : 一般女性 ： サァラの踊りループ2(chr5317 サァラ) Mixamo「Pagode」'])
    CallFunction("DadaPlayMotion", ['chr5317', 'AniEv05001', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_119")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_120", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['1 : 一般男性 ： 男性の踊り Mixamo「Dancing Runnig Man」'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv05015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_120")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_121", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv05020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_121")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_122", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 : 一般男性 ： アタッシュケース持ち待機(chr0785 半グレ)'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEv41500', INT(0), LoadVar("VAR_1"), '', 'AniAttachE00kmo00', 'AniDetachE00kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_122")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_123", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : ヴァン ： 車の運転席に乗る Mixamo「Entering Car」vcar000'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55000', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_123")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_124", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : PUトラック ： 車の運転席に乗る Mixamo「Entering Car」vcar000'])
    CallFunction("DadaPlayMotion", ['veh0000', 'AniEv55000', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_124")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_125", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : ヴァン ： 車の運転席から降りる Mixamo「Exiting Car」'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_125")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_126", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['7 : PUトラック ： 車の運転席から降りる Mixamo「Exiting Car」'])
    CallFunction("DadaPlayMotion", ['veh0000', 'AniEv55005', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_126")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_127", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['8 : ヴァン ： 車を運転している Mixamo「Driving」'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_127")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_128", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['9 : アーロン ： 車を運転している Mixamo「Driving」'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_128")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_129", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['10 : キンケイド ： 車を運転している Mixamo「Driving」'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_129")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_130", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['11 : リゼット ： 車を運転している Mixamo「Driving」'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_130")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_131", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['12 : 一般男性 ： 車を運転している Mixamo「Driving」(chr0318 マクシム 他)'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_131")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_132", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['13 : 一般女性 ： 車を運転している Mixamo「Driving」(ユニファ 他)'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_132")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_133", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['14 : PUトラック ： 車を運転している'])
    CallFunction("DadaPlayMotion", ['veh0000', 'AniEv55010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_133")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_134", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['15 : ヴァン ： 車のハンドルを握って停止中'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_134")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_135", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['16 : アーロン ： 車のハンドルを握って停止中'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_135")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_136", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['17 : キンケイド ： 車のハンドルを握って停止中'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_136")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_137", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['18 : リゼット ： 車のハンドルを握って停止中'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_137")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_138", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['19 : 一般男性 ： 車のハンドルを握って停止中(chr0318 マクシム)'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_138")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_139", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['20 : 一般女性 ： 車のハンドルを握って停止中(chr5300 ナージェ)'])
    CallFunction("DadaPlayMotion", ['chr5300', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_139")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_140", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['21 : PUトラック ： 車のハンドルを握って停止中'])
    CallFunction("DadaPlayMotion", ['veh0000', 'AniEv55015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_140")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_141", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['22 : ヴァン ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_141")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_142", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['23 : アーロン ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_142")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_143", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['24 : カトル ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_143")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_144", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['25 : ベルガルド ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_144")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_145", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['26 : キンケイド ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_145")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_146", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['27 : アニエス ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_146")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_147", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['28 : リゼット ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_147")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_148", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['29 : 一般男性 ： 運転中の車のシートに座っている(chr0318 マクシム)'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_148")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_149", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['30 : 一般女性 ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv55020_2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_149")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_150", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['31 : PUトラック ： 運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['veh0000', 'AniEv55020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_150")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_151", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['32 : ヴァン ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_151")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_152", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['33 : アーロン ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_152")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_153", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['34 : カトル ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_153")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_154", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['35 : ベルガルド ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_154")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_155", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['36 : キンケイド ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_155")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_156", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['37 : アニエス ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_156")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_157", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['38 : リゼット ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_157")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_158", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['39 : 一般女性 ： 停止中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv55025_2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_158")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_159", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['40 : アサルトフレーム ： 悪あがきの砲撃'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82110', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_159")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_160", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['41 : アサルトフレーム ： 超強化魔柱にレーザーバンカーで大打撃'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82125', INT(0), LoadVar("VAR_1"), 'AniEvRun', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_160")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_161", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['42 : アサルトフレーム ： 超強化魔柱をＡＦのパワーで強引にねじ伏せる'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82130', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_161")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_162", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['43 : ヴァルター ： 戦闘待機から待機になる'])
    CallFunction("DadaPlayMotion", ['chr0113', 'AniEvBtlDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_162")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_163", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['44 : チンピラ（拳銃） ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEvBtlDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_163")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_164", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['45 : ベルガルド ： 導力バイクに跨って運転中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeRun', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_164")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_165", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['46 : ベルガルド ： 導力バイクに跨って停止中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeWait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_165")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_166", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['47 : アサルトフレーム ： 座っている'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEvSitDown', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_166")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_167", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['48 : アサルトフレーム ： 立ち上がる'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEvStandUp', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_167")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_168", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['49 : 一般男性 ： 泣いている'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleCrying', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_168")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_169", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['50 : 一般男性 ： リズムに乗っている'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleNorinori', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_169")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_170", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['51 : 一般男性 ： 腰が曲がった立ち'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleOtosiyori', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_170")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_171", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['52 : 一般男性 ： 応援している1'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleOuen', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_171")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_172", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['53 : 一般男性 ： 応援している2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleOuen2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_172")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_173", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['54 : 一般男性 ： 背伸び立ち(子供会話)'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleSenobi', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_173")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_174", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['55 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCartalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_174")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_175", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['56 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCarwait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_175")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_176", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['57 : 一般男性 ： ピアノを弾く'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitPiano', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_176")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_177", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['58 : 一般男性 ： 整備中2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSeibi2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_177")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_178", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['59 : 一般男性 ： 整備中3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSeibi3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_178")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_179", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['60 : 一般男性 ： 机にうっつぷす'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitUttupusu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_179")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_180", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_180")

    JumpWhenFalse("Loc_181", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_182')

    Label("Loc_181")

    JumpWhenFalse("Loc_183", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_184')
    JUMP('Loc_182')

    Label("Loc_183")

    JumpWhenFalse("Loc_185", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_186", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_186")

    JUMP('Loc_182')

    Label("Loc_185")

    JUMP('Loc_118')

    Label("Loc_182")

    JUMP('Loc_184')

    Label("Loc_118")

    JumpWhenFalse("Loc_187", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_187")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x17ea1
    set_current_function("TestMouth")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<#E_0#B_0#M_2>', UNDEF(0x0), 'Hello', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<#E[1]#B_0#M[F]>', UNDEF(0x0), '(Inner monologue)', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<#E_0#B_0#M_2>', UNDEF(0x0), 'Hello', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '<#E[1]#B_0#M[F]>', UNDEF(0x0), '(Inner monologue)', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TestMouth

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(65534), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0002', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    Command("Cmd_text_00", [LoadVar("VAR_0"), '<#E_0#B_0#M_2>', 'Olá'])
    CallFunction("wait_prompt", [])
    CallFunction("debug_wait", [])
    Command("Cmd_text_00", [LoadVar("VAR_0"), '<#E[1]#B_0#M[F]>', '(Monólogo interior)'])
    CallFunction("wait_prompt", [])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x18042
    set_current_function("PlayTestEv55185")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55185', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachE09kmo90World', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55185', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55185', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachE09kmo90World', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55185', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions PlayTestEv55185

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.47699999809265137), FLOAT(1.3819999694824219), FLOAT(0.6970000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.079999923706055), FLOAT(101.37298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(58.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(11101)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(11116)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0000', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0004', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv55010'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv55185'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachE09kmo90World', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55185', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv55010', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("reset_flag", [INT(3)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1839e
    set_current_function("PlayTestEv55195")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6299998760223389), UNDEF(0x0), FLOAT(1.864999771118164), UNDEF(0x0), FLOAT(-4.654998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.993000030517578), UNDEF(0x0), FLOAT(-155.13897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vship010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55195', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55195', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6299998760223389), UNDEF(0x0), FLOAT(1.864999771118164), UNDEF(0x0), FLOAT(-4.654998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.993000030517578), UNDEF(0x0), FLOAT(-155.13897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vship010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55195', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55195', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions PlayTestEv55195

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.6299998760223389), FLOAT(1.864999771118164), FLOAT(-4.654998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.993000030517578), FLOAT(-155.13897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(58.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(11101)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(11116)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'vship010', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000_c00', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv55195'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55195', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("reset_flag", [INT(3)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1868e
    set_current_function("PlayTestEv55185_2")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRun2', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRun2', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvRun2', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRun2', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions PlayTestEv55185_2

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.47699999809265137), FLOAT(1.3819999694824219), FLOAT(0.6970000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.079999923706055), FLOAT(101.37298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(58.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(11101)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(11116)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0000', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEvRun2'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv55010'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55010', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvRun2', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("reset_flag", [INT(3)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x189c1
    set_current_function("PlayTestEv46026")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5316', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0224', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv46025', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv46026', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniAttachEqu0224', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['chrx001_m_ev46026_st_gs', UNDEF(0x0), 'ev46026_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0224', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv46025', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv46026', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['ev46026_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0224', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5316', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0224', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv46025', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv46026', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniAttachEqu0224', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['chrx001_m_ev46026_st_gs', UNDEF(0x0), 'ev46026_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0224', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv46025', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv46026', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['ev46026_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0224', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv46026

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5316', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0224', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv46025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv46026'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniAttachEqu0224'])
    CallFunction("event_maya_scene_load_animeclip", ['chrx001_m_ev46026_st_gs', 'ev46026_st_gs', INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point2', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachEqu0224', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv46025', INT(0), INT(1), INT(0)])
    CallFunction("wait_f", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv46026', INT(0), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev46026_st_gs', INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(21), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniDetachEqu0224', INT(-1), INT(1), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x18d9b
    set_current_function("PlayTestEv82170")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh5004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82170', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82170', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82175', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82175', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82175', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82175', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82170', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82170', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh5004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5119', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82170', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82170', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82175', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82175', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82175', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82175', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82170', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82170', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions PlayTestEv82170

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.47699999809265137), FLOAT(1.3819999694824219), FLOAT(0.6970000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.079999923706055), FLOAT(101.37298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(58.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(11101)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(11116)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(11117)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh5004', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0120', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5119', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniRun'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniWait'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82170'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv82170'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82175'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv82175'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_2"), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82175', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv82175', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniWait', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82170', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv82170', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_set_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("reset_flag", [INT(3)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x19289
    set_current_function("PlayTestEv88030")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv88030', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0441Up', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv88030', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv88030', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0441Up', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv88030', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv88030

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chrx010', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv88030'])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachEqu0441Up', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv88030', INT(0), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x19450
    set_current_function("PlayTestKaiwa")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0805_c10', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvKangeiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvKaiwaSimple', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvKangeiLoop', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniEvKaiwaSimple', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_0#g_0#M[#50sB454#0x]#B_0#S[0]#P[0]#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0805_c10', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvKangeiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvKaiwaSimple', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvKangeiLoop', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniEvKaiwaSimple', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#l_0#G_0#g_0#M[#50sB454#0x]#B_0#S[0]#P[0]#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestKaiwa

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0805_c10', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(180)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEvKangeiLoop'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEvKaiwaSimple'])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvKangeiLoop', INT(0), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniEvKaiwaSimple', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#L_0#l_0#G_0#g_0#M[#50sB454#0x]#B_0#S[0]#P[0]#H[0]'])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x19645
    set_current_function("PlayTestEv55020")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5315', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55020_3', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020_3', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(1.3819999694824219), UNDEF(0x0), FLOAT(0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.079999923706055), UNDEF(0x0), FLOAT(101.37298583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0489997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(58.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5315', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv55020_3', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020_3', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions PlayTestEv55020

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.47699999809265137), FLOAT(1.3819999694824219), FLOAT(0.6970000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.079999923706055), FLOAT(101.37298583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0489997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(58.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(11101)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(11116)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0000', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5315', '', or1(or1(or1(INT(4), INT(8)), INT(16)), INT(2))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv55010'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv55020_3'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55020_3', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv55010', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("reset_flag", [INT(3)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x19978
    set_current_function("DadaPlay0421")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： 右手をピストルの形にしてパーンと撃つしぐさ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122', UNDEF(0x0), 'AniEv00245', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： 死亡モーションの状態から、銃の引き金を引く', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122', UNDEF(0x0), 'AniEv00250', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlDeadLoop', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 壁に手をつきながら立つ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv09085', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 壁に手をつきながら、覚束ない足取りで進む', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv09085w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 覆面を外そうとして、指をかけるところまで', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv43020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 覆面を取り終わり、手を降ろしているところ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv43021', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： 右手をピストルの形にしてパーンと撃つしぐさ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122', UNDEF(0x0), 'AniEv00245', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： 死亡モーションの状態から、銃の引き金を引く', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122', UNDEF(0x0), 'AniEv00250', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlDeadLoop', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 壁に手をつきながら立つ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv09085', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 壁に手をつきながら、覚束ない足取りで進む', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv09085w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 覆面を外そうとして、指をかけるところまで', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv43020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 覆面を取り終わり、手を降ろしているところ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv43021', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0421

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_199")

    JumpWhenFalse("Loc_188", lowerthan(LoadVar("VAR_0"), INT(7)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_189", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : イクス ： 右手をピストルの形にしてパーンと撃つしぐさ'])
    CallFunction("DadaPlayMotion", ['chr0122', 'AniEv00245', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_189")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_190", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : イクス ： 死亡モーションの状態から、銃の引き金を引く'])
    CallFunction("DadaPlayMotion", ['chr0122', 'AniEv00250', INT(0), LoadVar("VAR_1"), 'AniEvBtlDeadLoop', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_190")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_191", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 壁に手をつきながら立つ'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv09085', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_191")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_192", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 壁に手をつきながら、覚束ない足取りで進む'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv09085w', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_192")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_193", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 覆面を外そうとして、指をかけるところまで'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv43020', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_193")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_194", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 覆面を取り終わり、手を降ろしているところ'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv43021', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_194")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_195", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_195")

    JumpWhenFalse("Loc_196", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_197')

    Label("Loc_196")

    JumpWhenFalse("Loc_198", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_199')
    JUMP('Loc_197')

    Label("Loc_198")

    JumpWhenFalse("Loc_200", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_201", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_201")

    JUMP('Loc_197')

    Label("Loc_200")

    JUMP('Loc_188')

    Label("Loc_197")

    JUMP('Loc_199')

    Label("Loc_188")

    JumpWhenFalse("Loc_202", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_202")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x19e33
    set_current_function("DadaPlay0426")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： 地面に散らばった書類を拾い集めるような動作（イクスの変装\u3000★chr0122？）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c00', UNDEF(0x0), 'AniEv01015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァルター ： 倒れているデミグレンデルに連続して殴りつけるループ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0), 'AniEv04070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アサルトライフル２丁を取り出して構える（chr5326\u3000ドミニク）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv39080', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0412', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アサルトライフル２丁を乱射する（chr5326\u3000ドミニク）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv39085', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0412', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アサルトライフル２丁を捨ててロケットランチャーを取り出す（chr5326\u3000ドミニク）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv39090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0412', UNDEF(0x0), 'AniDetachEqu0412', UNDEF(0x0), '', UNDEF(0x0), 'AniDetachEqu0411', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 起動スイッチを取り出す(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv40720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachE13kmo01', UNDEF(0x0), 'AniDetachE13kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： ゲネシスを受け取る（両手で受け取ったゲネシスを胸の前にもってくる）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv40750', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0301_c04', UNDEF(0x0), 'AniDetachEqu0301_c04', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： ゲネシスを取り出した後のモーションから、続けてゲネシスの外殻を空いた手で取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv40760', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c05Equ0301_c06bcd', UNDEF(0x0), 'AniDetachEqu0301_c05Equ0301_c06bcd', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 手に持ったゲネシスの外殻を高く掲げる(chr0334 ガウラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0334', UNDEF(0x0), 'AniEv40765', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c06bcd', UNDEF(0x0), 'AniDetachEqu0301_c06bcd', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： お辞儀からトランクを落とす（chr0122_c01）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c00', UNDEF(0x0), 'AniEv41585', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachA00kmo95', UNDEF(0x0), 'AniDetachA00kmo95', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 覆面を取り終わり、手を降ろしているところ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv43021', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0312_c00', UNDEF(0x0), 'AniDetachEqu0312_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： 地面に散らばった書類を拾い集めるような動作（イクスの変装\u3000★chr0122？）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c00', UNDEF(0x0), 'AniEv01015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァルター ： 倒れているデミグレンデルに連続して殴りつけるループ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0), 'AniEv04070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アサルトライフル２丁を取り出して構える（chr5326\u3000ドミニク）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv39080', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0412', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アサルトライフル２丁を乱射する（chr5326\u3000ドミニク）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv39085', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0412', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アサルトライフル２丁を捨ててロケットランチャーを取り出す（chr5326\u3000ドミニク）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv39090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0412', UNDEF(0x0), 'AniDetachEqu0412', UNDEF(0x0), '', UNDEF(0x0), 'AniDetachEqu0411', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 起動スイッチを取り出す(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv40720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachE13kmo01', UNDEF(0x0), 'AniDetachE13kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： ゲネシスを受け取る（両手で受け取ったゲネシスを胸の前にもってくる）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv40750', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0301_c04', UNDEF(0x0), 'AniDetachEqu0301_c04', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： ゲネシスを取り出した後のモーションから、続けてゲネシスの外殻を空いた手で取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv40760', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c05Equ0301_c06bcd', UNDEF(0x0), 'AniDetachEqu0301_c05Equ0301_c06bcd', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 手に持ったゲネシスの外殻を高く掲げる(chr0334 ガウラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0334', UNDEF(0x0), 'AniEv40765', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c06bcd', UNDEF(0x0), 'AniDetachEqu0301_c06bcd', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： お辞儀からトランクを落とす（chr0122_c01）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c00', UNDEF(0x0), 'AniEv41585', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachA00kmo95', UNDEF(0x0), 'AniDetachA00kmo95', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ガーデンマスター ： 覆面を取り終わり、手を降ろしているところ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0), 'AniEv43021', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0312_c00', UNDEF(0x0), 'AniDetachEqu0312_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0426

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_219")

    JumpWhenFalse("Loc_203", lowerthan(LoadVar("VAR_0"), INT(12)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_204", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : イクス ： 地面に散らばった書類を拾い集めるような動作（イクスの変装\u3000★chr0122？）'])
    CallFunction("DadaPlayMotion", ['chr0122_c00', 'AniEv01015', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_204")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_205", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァルター ： 倒れているデミグレンデルに連続して殴りつけるループ'])
    CallFunction("DadaPlayMotion", ['chr0113', 'AniEv04070', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_205")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_206", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： アサルトライフル２丁を取り出して構える（chr5326\u3000ドミニク）'])
    CallFunction("DadaPlayMotion", ['chr5326', 'AniEv39080', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachEqu0412', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_206")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_207", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： アサルトライフル２丁を乱射する（chr5326\u3000ドミニク）'])
    CallFunction("DadaPlayMotion", ['chr5326', 'AniEv39085', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0412', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_207")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_208", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： アサルトライフル２丁を捨ててロケットランチャーを取り出す（chr5326\u3000ドミニク）'])
    CallFunction("DadaPlayMotion", ['chr5326', 'AniEv39090', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0412', 'AniDetachEqu0412', '', 'AniDetachEqu0411', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_208")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_209", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 起動スイッチを取り出す(chr5323 ロザリー開発主任)'])
    CallFunction("DadaPlayMotion", ['chr5323', 'AniEv40720', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachE13kmo01', 'AniDetachE13kmo01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_209")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_210", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： ゲネシスを受け取る（両手で受け取ったゲネシスを胸の前にもってくる）'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv40750', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachEqu0301_c04', 'AniDetachEqu0301_c04', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_210")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_211", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： ゲネシスを取り出した後のモーションから、続けてゲネシスの外殻を空いた手で取り出す'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv40760', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301_c05Equ0301_c06bcd', 'AniDetachEqu0301_c05Equ0301_c06bcd', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_211")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_212", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 手に持ったゲネシスの外殻を高く掲げる(chr0334 ガウラン)'])
    CallFunction("DadaPlayMotion", ['chr0334', 'AniEv40765', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301_c06bcd', 'AniDetachEqu0301_c06bcd', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_212")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_213", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : イクス ： お辞儀からトランクを落とす（chr0122_c01）'])
    CallFunction("DadaPlayMotion", ['chr0122_c00', 'AniEv41585', INT(0), LoadVar("VAR_1"), '', 'AniAttachA00kmo95', 'AniDetachA00kmo95', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_213")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_214", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ガーデンマスター ： 覆面を取り終わり、手を降ろしているところ'])
    CallFunction("DadaPlayMotion", ['chr0121', 'AniEv43021', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0312_c00', 'AniDetachEqu0312_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_214")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_215", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_215")

    JumpWhenFalse("Loc_216", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_217')

    Label("Loc_216")

    JumpWhenFalse("Loc_218", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_219')
    JUMP('Loc_217')

    Label("Loc_218")

    JumpWhenFalse("Loc_220", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_221", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_221")

    JUMP('Loc_217')

    Label("Loc_220")

    JUMP('Loc_203')

    Label("Loc_217")

    JUMP('Loc_219')

    Label("Loc_203")

    JumpWhenFalse("Loc_222", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_222")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1a5b9
    set_current_function("DadaPlay0513")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ハーウッド ： 片足を引いて手を前に持ってくる、貴族風の一礼（礼をしたところで停止、喋るため顔を上げ気味）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0118', UNDEF(0x0), 'AniEv01065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 横回転を中心とした伝統舞踊（chr5318\u3000シャヒーナ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05075', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ハーウッド ： 片足を引いて手を前に持ってくる、貴族風の一礼（礼をしたところで停止、喋るため顔を上げ気味）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0118', UNDEF(0x0), 'AniEv01065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 横回転を中心とした伝統舞踊（chr5318\u3000シャヒーナ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05075', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0513

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_230")

    JumpWhenFalse("Loc_223", lowerthan(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_224", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ハーウッド ： 片足を引いて手を前に持ってくる、貴族風の一礼（礼をしたところで停止、喋るため顔を上げ気味）'])
    CallFunction("DadaPlayMotion", ['chr0118', 'AniEv01065', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_224")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_225", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 横回転を中心とした伝統舞踊（chr5318\u3000シャヒーナ）'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05075', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_225")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_226", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_226")

    JumpWhenFalse("Loc_227", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_228')

    Label("Loc_227")

    JumpWhenFalse("Loc_229", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_230')
    JUMP('Loc_228')

    Label("Loc_229")

    JumpWhenFalse("Loc_231", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_232", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_232")

    JUMP('Loc_228')

    Label("Loc_231")

    JUMP('Loc_223')

    Label("Loc_228")

    JUMP('Loc_230')

    Label("Loc_223")

    JumpWhenFalse("Loc_233", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_233")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1a838
    set_current_function("DadaPlay0518")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 花嫁NPCがブーケを投げる準備', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv43025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0453', UNDEF(0x0), 'AniDetachEqu0453', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 手持ち花火を持つ（男性_立ち）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0652', UNDEF(0x0), 'AniEv44530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 手持ち花火を持つ（女性_立ち）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv44530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 手持ち花火を持つ（男性_しゃがみ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0652', UNDEF(0x0), 'AniEv44530s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 手持ち花火を持つ（女性_しゃがみ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv44530s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 花嫁NPCがブーケを投げる準備', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv43025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0453', UNDEF(0x0), 'AniDetachEqu0453', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 手持ち花火を持つ（男性_立ち）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0652', UNDEF(0x0), 'AniEv44530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 手持ち花火を持つ（女性_立ち）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv44530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 手持ち花火を持つ（男性_しゃがみ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0652', UNDEF(0x0), 'AniEv44530s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 手持ち花火を持つ（女性_しゃがみ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv44530s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE26kmo00', UNDEF(0x0), 'AniDetachE26kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0518

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_244")

    JumpWhenFalse("Loc_234", lowerthan(LoadVar("VAR_0"), INT(6)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_235", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 花嫁NPCがブーケを投げる準備'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv43025', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0453', 'AniDetachEqu0453', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_235")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_236", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 手持ち花火を持つ（男性_立ち）'])
    CallFunction("DadaPlayMotion", ['chr0652', 'AniEv44530', INT(0), LoadVar("VAR_1"), '', 'AniAttachE26kmo00', 'AniDetachE26kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_236")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_237", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 手持ち花火を持つ（女性_立ち）'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv44530', INT(0), LoadVar("VAR_1"), '', 'AniAttachE26kmo00', 'AniDetachE26kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_237")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_238", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 手持ち花火を持つ（男性_しゃがみ）'])
    CallFunction("DadaPlayMotion", ['chr0652', 'AniEv44530s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE26kmo00', 'AniDetachE26kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_238")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_239", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 手持ち花火を持つ（女性_しゃがみ）'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv44530s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE26kmo00', 'AniDetachE26kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_239")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_240", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_240")

    JumpWhenFalse("Loc_241", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_242')

    Label("Loc_241")

    JumpWhenFalse("Loc_243", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_244')
    JUMP('Loc_242')

    Label("Loc_243")

    JumpWhenFalse("Loc_245", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_246", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_246")

    JUMP('Loc_242')

    Label("Loc_245")

    JUMP('Loc_234')

    Label("Loc_242")

    JUMP('Loc_244')

    Label("Loc_234")

    JumpWhenFalse("Loc_247", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_247")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1ac64
    set_current_function("DadaPlay0518_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： ヴァンが教科書を持つモーション', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv41040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo12LeftHand', UNDEF(0x0), 'AniDetachE09kmo12LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： ヴァンが教科書を持つモーション', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv41040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo12LeftHand', UNDEF(0x0), 'AniDetachE09kmo12LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0518_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_254")

    JumpWhenFalse("Loc_248", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_249", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： ヴァンが教科書を持つモーション'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv41040', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09kmo12LeftHand', 'AniDetachE09kmo12LeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_249")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_250", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_250")

    JumpWhenFalse("Loc_251", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_252')

    Label("Loc_251")

    JumpWhenFalse("Loc_253", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_254')
    JUMP('Loc_252')

    Label("Loc_253")

    JumpWhenFalse("Loc_255", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_256", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_256")

    JUMP('Loc_252')

    Label("Loc_255")

    JUMP('Loc_248')

    Label("Loc_252")

    JUMP('Loc_254')

    Label("Loc_248")

    JumpWhenFalse("Loc_257", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_257")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1ae54
    set_current_function("DadaPlay0520")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 透明人間 ： 爆弾が投げ入れられ、転がる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chrx010', UNDEF(0x0), 'AniEv88020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE21obj00Up', UNDEF(0x0), 'AniDetachE21obj00Up', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 透明人間 ： 爆弾が投げ入れられ、転がる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chrx010', UNDEF(0x0), 'AniEv88020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE21obj00Up', UNDEF(0x0), 'AniDetachE21obj00Up', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0520

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_264")

    JumpWhenFalse("Loc_258", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_259", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 透明人間 ： 爆弾が投げ入れられ、転がる'])
    CallFunction("DadaPlayMotion", ['chrx010', 'AniEv88020', INT(0), LoadVar("VAR_1"), '', 'AniAttachE21obj00Up', 'AniDetachE21obj00Up', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_259")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_260", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_260")

    JumpWhenFalse("Loc_261", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_262')

    Label("Loc_261")

    JumpWhenFalse("Loc_263", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_264')
    JUMP('Loc_262')

    Label("Loc_263")

    JumpWhenFalse("Loc_265", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_266", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_266")

    JUMP('Loc_262')

    Label("Loc_265")

    JUMP('Loc_258')

    Label("Loc_262")

    JUMP('Loc_264')

    Label("Loc_258")

    JumpWhenFalse("Loc_267", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_267")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1b044
    set_current_function("DadaPlay0525")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エレイン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5114', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シズナ ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5117', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エレイン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5114', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シズナ ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5117', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0525

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_281")

    JumpWhenFalse("Loc_268", lowerthan(LoadVar("VAR_0"), INT(9)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_269", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : キンケイド ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_269")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_270", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0120', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_270")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_271", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リオン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0306', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_271")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_272", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : エレイン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5110', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_272")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_273", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : レン ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5114', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_273")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_274", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : シズナ ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5117', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_274")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_275", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_275")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_276", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5302', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_276")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_277", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_277")

    JumpWhenFalse("Loc_278", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_279')

    Label("Loc_278")

    JumpWhenFalse("Loc_280", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_281')
    JUMP('Loc_279')

    Label("Loc_280")

    JumpWhenFalse("Loc_282", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_283", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_283")

    JUMP('Loc_279')

    Label("Loc_282")

    JUMP('Loc_268')

    Label("Loc_279")

    JUMP('Loc_281')

    Label("Loc_268")

    JumpWhenFalse("Loc_284", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_284")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1b61d
    set_current_function("DadaPlay0525_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 転んだ状態から手を伸ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv01082', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 転んだ状態から手を伸ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv01082', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0525_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_291")

    JumpWhenFalse("Loc_285", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_286", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： 転んだ状態から手を伸ばす'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv01082', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_286")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_287", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_287")

    JumpWhenFalse("Loc_288", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_289')

    Label("Loc_288")

    JumpWhenFalse("Loc_290", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_291')
    JUMP('Loc_289')

    Label("Loc_290")

    JumpWhenFalse("Loc_292", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_293", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_293")

    JUMP('Loc_289')

    Label("Loc_292")

    JUMP('Loc_285')

    Label("Loc_289")

    JUMP('Loc_291')

    Label("Loc_285")

    JumpWhenFalse("Loc_294", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_294")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1b80d
    set_current_function("DadaPlay0525_3")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 光の塊からラピスに戻る際のポーズ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv01115', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 緋のアルテラ ： 光の塊からラピスに戻る際のポーズ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5009', UNDEF(0x0), 'AniEv01115', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0525_3

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_301")

    JumpWhenFalse("Loc_295", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_296", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 緋のアルテラ ： 光の塊からラピスに戻る際のポーズ'])
    CallFunction("DadaPlayMotion", ['chr5009', 'AniEv01115', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_296")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_297", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_297")

    JumpWhenFalse("Loc_298", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_299')

    Label("Loc_298")

    JumpWhenFalse("Loc_300", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_301')
    JUMP('Loc_299')

    Label("Loc_300")

    JumpWhenFalse("Loc_302", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_303", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_303")

    JUMP('Loc_299')

    Label("Loc_302")

    JUMP('Loc_295')

    Label("Loc_299")

    JUMP('Loc_301')

    Label("Loc_295")

    JumpWhenFalse("Loc_304", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_304")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1b9fd
    set_current_function("DadaPlay0526")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： アニエスの手に数個のゲネシスが載っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv40820', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c00_01', UNDEF(0x0), 'AniDetachEqu0301_c00_01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： アニエスの手に数個のゲネシスが載っている', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv40820', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c00_01', UNDEF(0x0), 'AniDetachEqu0301_c00_01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0526

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_311")

    JumpWhenFalse("Loc_305", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_306", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： アニエスの手に数個のゲネシスが載っている'])
    CallFunction("DadaPlayMotion", ['chr5001_c10', 'AniEv40820', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301_c00_01', 'AniDetachEqu0301_c00_01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_306")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_307", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_307")

    JumpWhenFalse("Loc_308", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_309')

    Label("Loc_308")

    JumpWhenFalse("Loc_310", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_311')
    JUMP('Loc_309')

    Label("Loc_310")

    JumpWhenFalse("Loc_312", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_313", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_313")

    JUMP('Loc_309')

    Label("Loc_312")

    JUMP('Loc_305')

    Label("Loc_309")

    JUMP('Loc_311')

    Label("Loc_305")

    JumpWhenFalse("Loc_314", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_314")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1bbed
    set_current_function("DadaPlay0531")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： 手をかざす', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv00210', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： 手をかざした状態から、手を振るう', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv00215', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 片手で額を抑える', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv00220', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 前方を見据える体勢で片手で額を抑える', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv00221', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 両手を合わせ、やや頭を下げてメンゴ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv00225', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 頭を抱えながら叫ぶ（chr5314\u3000ハル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5314', UNDEF(0x0), 'AniEv00255', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 力尽きて倒れそうになる(chr5314\u3000ハル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5314', UNDEF(0x0), 'AniEv03635', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 扉が空いた車から、ヴァンが飛び出る', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55150', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： ゴロゴロ転がる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55151', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 転がって止まる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55152', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： 手をかざす', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv00210', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： 手をかざした状態から、手を振るう', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv00215', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 片手で額を抑える', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv00220', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 前方を見据える体勢で片手で額を抑える', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv00221', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： 両手を合わせ、やや頭を下げてメンゴ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5302', UNDEF(0x0), 'AniEv00225', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 頭を抱えながら叫ぶ（chr5314\u3000ハル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5314', UNDEF(0x0), 'AniEv00255', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 力尽きて倒れそうになる(chr5314\u3000ハル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5314', UNDEF(0x0), 'AniEv03635', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 扉が空いた車から、ヴァンが飛び出る', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55150', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： ゴロゴロ転がる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55151', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 転がって止まる', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55152', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0531

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_330")

    JumpWhenFalse("Loc_315", lowerthan(LoadVar("VAR_0"), INT(11)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_316", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リオン ： 手をかざす'])
    CallFunction("DadaPlayMotion", ['chr0306', 'AniEv00210', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_316")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_317", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リオン ： 手をかざした状態から、手を振るう'])
    CallFunction("DadaPlayMotion", ['chr0306', 'AniEv00215', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_317")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_318", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： 片手で額を抑える'])
    CallFunction("DadaPlayMotion", ['chr5302', 'AniEv00220', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_318")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_319", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： 前方を見据える体勢で片手で額を抑える'])
    CallFunction("DadaPlayMotion", ['chr5302', 'AniEv00221', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_319")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_320", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： 両手を合わせ、やや頭を下げてメンゴ'])
    CallFunction("DadaPlayMotion", ['chr5302', 'AniEv00225', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_320")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_321", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 頭を抱えながら叫ぶ（chr5314\u3000ハル）'])
    CallFunction("DadaPlayMotion", ['chr5314', 'AniEv00255', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_321")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_322", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 力尽きて倒れそうになる(chr5314\u3000ハル）'])
    CallFunction("DadaPlayMotion", ['chr5314', 'AniEv03635', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_322")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_323", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： 扉が空いた車から、ヴァンが飛び出る'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55150', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_323")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_324", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： ゴロゴロ転がる'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55151', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_324")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_325", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： 転がって止まる'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55152', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_325")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_326", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_326")

    JumpWhenFalse("Loc_327", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_328')

    Label("Loc_327")

    JumpWhenFalse("Loc_329", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_330')
    JUMP('Loc_328')

    Label("Loc_329")

    JumpWhenFalse("Loc_331", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_332", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_332")

    JUMP('Loc_328')

    Label("Loc_331")

    JUMP('Loc_315')

    Label("Loc_328")

    JUMP('Loc_330')

    Label("Loc_315")

    JumpWhenFalse("Loc_333", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_333")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1c2e4
    set_current_function("DadaPlay0531_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 水鉄砲戦：水鉄砲持ち待機', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45505', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0450_c00', UNDEF(0x0), 'AniDetachEqu0450_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 水鉄砲戦：水鉄砲持ち走り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45505r', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0450_c00', UNDEF(0x0), 'AniDetachEqu0450_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 水鉄砲戦：水鉄砲撃ち', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0450_c00', UNDEF(0x0), 'AniDetachEqu0450_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 水鉄砲戦：水鉄砲持ち待機', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45505', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0450_c00', UNDEF(0x0), 'AniDetachEqu0450_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 水鉄砲戦：水鉄砲持ち走り', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45505r', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0450_c00', UNDEF(0x0), 'AniDetachEqu0450_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： 水鉄砲戦：水鉄砲撃ち', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0450_c00', UNDEF(0x0), 'AniDetachEqu0450_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0531_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_342")

    JumpWhenFalse("Loc_334", lowerthan(LoadVar("VAR_0"), INT(4)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_335", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： 水鉄砲戦：水鉄砲持ち待機'])
    CallFunction("DadaPlayMotion", ['chr5119_c01', 'AniEv45505', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0450_c00', 'AniDetachEqu0450_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_335")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_336", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： 水鉄砲戦：水鉄砲持ち走り'])
    CallFunction("DadaPlayMotion", ['chr5119_c01', 'AniEv45505r', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0450_c00', 'AniDetachEqu0450_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_336")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_337", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： 水鉄砲戦：水鉄砲撃ち'])
    CallFunction("DadaPlayMotion", ['chr5119_c01', 'AniEv45510', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0450_c00', 'AniDetachEqu0450_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_337")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_338", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_338")

    JumpWhenFalse("Loc_339", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_340')

    Label("Loc_339")

    JumpWhenFalse("Loc_341", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_342')
    JUMP('Loc_340')

    Label("Loc_341")

    JumpWhenFalse("Loc_343", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_344", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_344")

    JUMP('Loc_340')

    Label("Loc_343")

    JUMP('Loc_334')

    Label("Loc_340")

    JUMP('Loc_342')

    Label("Loc_334")

    JumpWhenFalse("Loc_345", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_345")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1c5f2
    set_current_function("DadaPlay0602_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カシム ： 空中のミラーデバイスに向けてバスターランサーを発射', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34527', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEv30140', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カシム ： 空中のミラーデバイスに向けてバスターランサーを発射', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34527', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEv30140', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0602_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_352")

    JumpWhenFalse("Loc_346", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_347", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カシム ： 空中のミラーデバイスに向けてバスターランサーを発射'])
    CallFunction("DadaPlayMotion", ['chr0303', 'AniEv34527', INT(0), LoadVar("VAR_1"), 'AniEv30140', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_347")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_348", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_348")

    JumpWhenFalse("Loc_349", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_350')

    Label("Loc_349")

    JumpWhenFalse("Loc_351", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_352')
    JUMP('Loc_350')

    Label("Loc_351")

    JumpWhenFalse("Loc_353", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_354", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_354")

    JUMP('Loc_350')

    Label("Loc_353")

    JUMP('Loc_346')

    Label("Loc_350")

    JUMP('Loc_352')

    Label("Loc_346")

    JumpWhenFalse("Loc_355", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_355")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1c7e2
    set_current_function("DadaPlay0617")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アシェンの符持ち待機（chr5316\u3000アシェン）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5316', UNDEF(0x0), 'AniEv46025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0224', UNDEF(0x0), 'AniDetachEqu0224', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： アシェンの符持ち待機（chr5316\u3000アシェン）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5316', UNDEF(0x0), 'AniEv46025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0224', UNDEF(0x0), 'AniDetachEqu0224', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0617

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_362")

    JumpWhenFalse("Loc_356", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_357", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： アシェンの符持ち待機（chr5316\u3000アシェン）'])
    CallFunction("DadaPlayMotion", ['chr5316', 'AniEv46025', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0224', 'AniDetachEqu0224', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_357")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_358", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_358")

    JumpWhenFalse("Loc_359", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_360')

    Label("Loc_359")

    JumpWhenFalse("Loc_361", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_362')
    JUMP('Loc_360')

    Label("Loc_361")

    JumpWhenFalse("Loc_363", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_364", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_364")

    JUMP('Loc_360')

    Label("Loc_363")

    JUMP('Loc_356')

    Label("Loc_360")

    JUMP('Loc_362')

    Label("Loc_356")

    JumpWhenFalse("Loc_365", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_365")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1c9d2
    set_current_function("DadaPlay0617_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： ゲネシス持ち武器出し戦闘待機', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv40815', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c06aLeftHand', UNDEF(0x0), 'AniDetachEqu0301_c06aLeftHand', UNDEF(0x0), 'AniAttachEqu0145', UNDEF(0x0), 'AniDetachEqu0145', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： ゲネシス持ち武器出し戦闘待機', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv40815', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c06aLeftHand', UNDEF(0x0), 'AniDetachEqu0301_c06aLeftHand', UNDEF(0x0), 'AniAttachEqu0145', UNDEF(0x0), 'AniDetachEqu0145', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0617_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_372")

    JumpWhenFalse("Loc_366", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_367", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： ゲネシス持ち武器出し戦闘待機'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv40815', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301_c06aLeftHand', 'AniDetachEqu0301_c06aLeftHand', 'AniAttachEqu0145', 'AniDetachEqu0145', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_367")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_368", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_368")

    JumpWhenFalse("Loc_369", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_370')

    Label("Loc_369")

    JumpWhenFalse("Loc_371", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_372')
    JUMP('Loc_370')

    Label("Loc_371")

    JumpWhenFalse("Loc_373", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_374", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_374")

    JUMP('Loc_370')

    Label("Loc_373")

    JUMP('Loc_366')

    Label("Loc_370")

    JUMP('Loc_372')

    Label("Loc_366")

    JumpWhenFalse("Loc_375", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_375")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1cbc2
    set_current_function("DadaPlay0617_3")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： ゲネシス持ち武器出し戦闘待機', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv40815', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c05LeftHand', UNDEF(0x0), 'AniDetachEqu0301_c05LeftHand', UNDEF(0x0), 'AniAttachEqu0145', UNDEF(0x0), 'AniDetachEqu0145', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： ゲネシス持ち武器出し戦闘待機', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv40815', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301_c05LeftHand', UNDEF(0x0), 'AniDetachEqu0301_c05LeftHand', UNDEF(0x0), 'AniAttachEqu0145', UNDEF(0x0), 'AniDetachEqu0145', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0617_3

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_382")

    JumpWhenFalse("Loc_376", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_377", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： ゲネシス持ち武器出し戦闘待機'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv40815', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301_c05LeftHand', 'AniDetachEqu0301_c05LeftHand', 'AniAttachEqu0145', 'AniDetachEqu0145', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_377")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_378", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_378")

    JumpWhenFalse("Loc_379", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_380')

    Label("Loc_379")

    JumpWhenFalse("Loc_381", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_382')
    JUMP('Loc_380')

    Label("Loc_381")

    JumpWhenFalse("Loc_383", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_384", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_384")

    JUMP('Loc_380')

    Label("Loc_383")

    JUMP('Loc_376')

    Label("Loc_380")

    JUMP('Loc_382')

    Label("Loc_376")

    JumpWhenFalse("Loc_385", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_385")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1cdb2
    set_current_function("DadaPlay0622")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 慌てて涙をぬぐう', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv00235', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 膝をついたまま泣き崩れる(chr5319 エスメレー)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv00280', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： キラッと決めポーズをする', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv01040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 慌てて涙をぬぐう', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv00235', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 膝をついたまま泣き崩れる(chr5319 エスメレー)', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv00280', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： キラッと決めポーズをする', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv01040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0622

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_394")

    JumpWhenFalse("Loc_386", lowerthan(LoadVar("VAR_0"), INT(4)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_387", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： 慌てて涙をぬぐう'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv00235', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_387")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_388", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 膝をついたまま泣き崩れる(chr5319 エスメレー)'])
    CallFunction("DadaPlayMotion", ['chr5319', 'AniEv00280', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_388")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_389", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： キラッと決めポーズをする'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv01040', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_389")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_390", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_390")

    JumpWhenFalse("Loc_391", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_392')

    Label("Loc_391")

    JumpWhenFalse("Loc_393", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_394')
    JUMP('Loc_392')

    Label("Loc_393")

    JumpWhenFalse("Loc_395", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_396", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_396")

    JUMP('Loc_392')

    Label("Loc_395")

    JUMP('Loc_386')

    Label("Loc_392")

    JUMP('Loc_394')

    Label("Loc_386")

    JumpWhenFalse("Loc_397", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_397")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1d0c0
    set_current_function("DadaPlay0622_2")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： ゲネシスをカバンから取り出し、両手持ち待機へ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv40735', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0301_c05', UNDEF(0x0), 'AniDetachEqu0301_c05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 座りでゲネシスを鞄から取り出し、両手持ち待機へ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv40735s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), 'AniAttachEqu0301_c05', UNDEF(0x0), 'AniDetachEqu0301_c05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： ゲネシスをカバンから取り出し、両手持ち待機へ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv40735', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0301_c05', UNDEF(0x0), 'AniDetachEqu0301_c05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 座りでゲネシスを鞄から取り出し、両手持ち待機へ', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c10', UNDEF(0x0), 'AniEv40735s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), 'AniAttachEqu0301_c05', UNDEF(0x0), 'AniDetachEqu0301_c05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0622_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_405")

    JumpWhenFalse("Loc_398", lowerthan(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_399", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： ゲネシスをカバンから取り出し、両手持ち待機へ'])
    CallFunction("DadaPlayMotion", ['chr5001_c10', 'AniEv40735', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachEqu0301_c05', 'AniDetachEqu0301_c05', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_399")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_400", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： 座りでゲネシスを鞄から取り出し、両手持ち待機へ'])
    CallFunction("DadaPlayMotion", ['chr5001_c10', 'AniEv40735s', INT(0), LoadVar("VAR_1"), 'AniSitWait', 'AniAttachEqu0301_c05', 'AniDetachEqu0301_c05', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_400")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_401", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_401")

    JumpWhenFalse("Loc_402", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_403')

    Label("Loc_402")

    JumpWhenFalse("Loc_404", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_405')
    JUMP('Loc_403')

    Label("Loc_404")

    JumpWhenFalse("Loc_406", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_407", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_407")

    JUMP('Loc_403')

    Label("Loc_406")

    JUMP('Loc_398')

    Label("Loc_403")

    JUMP('Loc_405')

    Label("Loc_398")

    JumpWhenFalse("Loc_408", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_408")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1d33f
    set_current_function("DadaPlay0628")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 頭を抱えながら叫ぶ（chr5300\u3000ナージェ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0), 'AniEv00255_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 頭を抱えながら叫ぶ（chr5300\u3000ナージェ）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0), 'AniEv00255_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0628

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_415")

    JumpWhenFalse("Loc_409", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_410", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 頭を抱えながら叫ぶ（chr5300\u3000ナージェ）'])
    CallFunction("DadaPlayMotion", ['chr5300', 'AniEv00255_2', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_410")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_411", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_411")

    JumpWhenFalse("Loc_412", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_413')

    Label("Loc_412")

    JumpWhenFalse("Loc_414", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_415')
    JUMP('Loc_413')

    Label("Loc_414")

    JumpWhenFalse("Loc_416", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_417", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_417")

    JUMP('Loc_413')

    Label("Loc_416")

    JUMP('Loc_409')

    Label("Loc_413")

    JUMP('Loc_415')

    Label("Loc_409")

    JumpWhenFalse("Loc_418", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_418")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1d52f
    set_current_function("DadaPlay0707")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 水泳：クロール', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000_c48', UNDEF(0x0), 'AniEv06025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 水泳：クロール', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c48', UNDEF(0x0), 'AniEv06025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： 水泳：クロール', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c48', UNDEF(0x0), 'AniEv06025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 立ち待機から泣き崩れる（chr5316\u3000アシェン）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5316', UNDEF(0x0), 'AniEv09080', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 水泳：クロール', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0000_c48', UNDEF(0x0), 'AniEv06025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 水泳：クロール', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c48', UNDEF(0x0), 'AniEv06025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： 水泳：クロール', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c48', UNDEF(0x0), 'AniEv06025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： 立ち待機から泣き崩れる（chr5316\u3000アシェン）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr5316', UNDEF(0x0), 'AniEv09080', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0707

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_428")

    JumpWhenFalse("Loc_419", lowerthan(LoadVar("VAR_0"), INT(5)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_420", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： 水泳：クロール'])
    CallFunction("DadaPlayMotion", ['chr0000_c48', 'AniEv06025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_420")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_421", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 水泳：クロール'])
    CallFunction("DadaPlayMotion", ['chr0004_c48', 'AniEv06025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_421")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_422", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： 水泳：クロール'])
    CallFunction("DadaPlayMotion", ['chr5005_c48', 'AniEv06025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_422")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_423", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： 立ち待機から泣き崩れる（chr5316\u3000アシェン）'])
    CallFunction("DadaPlayMotion", ['chr5316', 'AniEv09080', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_423")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_424", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_424")

    JumpWhenFalse("Loc_425", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_426')

    Label("Loc_425")

    JumpWhenFalse("Loc_427", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_428')
    JUMP('Loc_426')

    Label("Loc_427")

    JumpWhenFalse("Loc_429", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_430", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_430")

    JUMP('Loc_426')

    Label("Loc_429")

    JUMP('Loc_419')

    Label("Loc_426")

    JUMP('Loc_428')

    Label("Loc_419")

    JumpWhenFalse("Loc_431", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_431")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1d8cc
    set_current_function("DadaPlay0727")
    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 力尽き、天使の力が解放された後、落下開始（chr0004_c49\u3000天使カトル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c49', UNDEF(0x0), 'AniEv03625', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlDeadLoop', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 落下している状態から地面に接地する（chr0004_c49\u3000天使カトル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c49', UNDEF(0x0), 'AniEv03627', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 力尽き、天使の力が解放された後、落下開始（chr0004_c49\u3000天使カトル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c49', UNDEF(0x0), 'AniEv03625', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlDeadLoop', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 落下している状態から地面に接地する（chr0004_c49\u3000天使カトル）', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c49', UNDEF(0x0), 'AniEv03627', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0727

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_439")

    JumpWhenFalse("Loc_432", lowerthan(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_433", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 力尽き、天使の力が解放された後、落下開始（chr0004_c49\u3000天使カトル）'])
    CallFunction("DadaPlayMotion", ['chr0004_c49', 'AniEv03625', INT(0), LoadVar("VAR_1"), 'AniEvBtlDeadLoop', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_433")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_434", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 落下している状態から地面に接地する（chr0004_c49\u3000天使カトル）'])
    CallFunction("DadaPlayMotion", ['chr0004_c49', 'AniEv03627', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_434")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_435", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_435")

    JumpWhenFalse("Loc_436", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_437')

    Label("Loc_436")

    JumpWhenFalse("Loc_438", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_439')
    JUMP('Loc_437')

    Label("Loc_438")

    JumpWhenFalse("Loc_440", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_441", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_441")

    JUMP('Loc_437')

    Label("Loc_440")

    JUMP('Loc_432')

    Label("Loc_437")

    JUMP('Loc_439')

    Label("Loc_432")

    JumpWhenFalse("Loc_442", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_442")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()

    compile()

script()