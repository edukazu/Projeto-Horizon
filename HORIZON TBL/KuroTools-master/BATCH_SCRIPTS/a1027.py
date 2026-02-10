from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1027",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CreateChara",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CutsceneFunc0",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CutsceneFunc1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKHATE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKKURI",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_HATENA",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_HIYAASE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_PA",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_STOP",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_TEN",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_TEN_LOOP",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_WAIT",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EventTalk1000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTalk1000_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1001",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1001_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1002",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1002_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1004",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1004_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1005",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1005_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1006",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1006_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1008",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1008_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1009",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1009_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1010",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1010_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1011",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTest1011_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTestLP00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventTestLP00_END",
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
	name= "LP_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "LP_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "LookPointTest00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnDead",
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
	name= "ST_TEST",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetLeader",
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
	name= "TK_EventTest",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_EventTest1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_EventTest2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_EventTest3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_EventTest4",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_TEST",
	input_args  = [UNDEF(0x1)],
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
	name= "btl_is_battle",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_monster_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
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
	name= "camera_keyframe_set",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_keyframe_start",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "camera_lookat_chr",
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
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_check_function",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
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
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_set",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_emotion",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_emotion",
	input_args  = [UNDEF(0x1)],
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
	name= "effect_set_transform",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_transform_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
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
	name= "event_cutscene_load",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_cutscene_play",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_cutscene_setup",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_cutscene_wait",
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
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_load_anime_clip",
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
	name= "event_reset_allskip",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_set_no_del_chr",
	input_args  = [UNDEF(0x1)],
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
	name= "map_load_mons_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_load_npc_table",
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_change",
	input_args  = [UNDEF(0x1)],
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
	name= "party_is_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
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
	name= "party_set_leader",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "sound_play_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_se3D",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(-1), INT(0), INT(-1)],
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
	name= "ui_chr_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(300), INT(540), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_map_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(840), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_name_visual_wait",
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
#original file addr: 0x7368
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
#original file addr: 0x737e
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
#original file addr: 0x7394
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
#original file addr: 0x73aa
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
#original file addr: 0x73c0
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
#original file addr: 0x73ea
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
#original file addr: 0x7405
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
#original file addr: 0x7420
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
#original file addr: 0x7454
    set_current_function("chr_move_forward")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_forward

    Command("Cmd_characters_0A", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x747e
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
#original file addr: 0x7494
    set_current_function("chr_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_alpha

    Command("Cmd_characters_15", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x74b9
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
#original file addr: 0x74e8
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
#original file addr: 0x7517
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
#original file addr: 0x753c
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
#original file addr: 0x7561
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
#original file addr: 0x757c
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
#original file addr: 0x759c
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
#original file addr: 0x75b2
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
#original file addr: 0x75cd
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
#original file addr: 0x75e3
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
#original file addr: 0x7612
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
#original file addr: 0x7632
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
#original file addr: 0x7652
    set_current_function("event_cutscene_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_cutscene_load

    Command("Cmd_event_0D", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7668
    set_current_function("event_cutscene_setup")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

#Instructions event_cutscene_setup

    Command("Cmd_event_0F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7675
    set_current_function("event_cutscene_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

#Instructions event_cutscene_play

    Command("Cmd_event_10", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7682
    set_current_function("event_cutscene_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

#Instructions event_cutscene_wait

    Command("Cmd_event_11", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x768f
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
#original file addr: 0x76b4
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
#original file addr: 0x76d9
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
#original file addr: 0x76ef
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
#original file addr: 0x76fc
    set_current_function("sound_play_se3D")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se3D

    Command("Cmd_sound_12", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7753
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
#original file addr: 0x7769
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
#original file addr: 0x7776
    set_current_function("map_load_npc_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_npc_table

    Command("Cmd_map_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x778c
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
#original file addr: 0x77a2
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
#original file addr: 0x77c7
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
#original file addr: 0x77e2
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
#original file addr: 0x77fd
    set_current_function("chr_show_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(137), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_show_emotion

    Command("Cmd_characters_89", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7831
    set_current_function("chr_wait_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(138), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_emotion

    Command("Cmd_characters_8A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7847
    set_current_function("chr_stop_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(139), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_emotion

    Command("Cmd_characters_8B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x785d
    set_current_function("EMO_PA")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x789c
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x78db
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x791a
    set_current_function("EMO_HATENA")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HATENA

    CallFunction("chr_show_emotion", [INT(25), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7959
    set_current_function("EMO_TEN")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7998
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x79d7
    set_current_function("EMO_TEN_LOOP")
    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions EMO_TEN_LOOP

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a16
    set_current_function("EMO_WAIT")
    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WAIT

    CallFunction("chr_wait_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a35
    set_current_function("EMO_STOP")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_STOP

    CallFunction("chr_stop_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a54
    set_current_function("chr_set_check_function")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(170), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_check_function

    Command("Cmd_characters_AA", [INT(1), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a7a
    set_current_function("chr_status_set")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_set

    Command("Cmd_battlestatus_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a9a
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
#original file addr: 0x7ab0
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
#original file addr: 0x7ad0
    set_current_function("party_set_leader")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_set_leader

    Command("Cmd_party_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7aeb
    set_current_function("party_change")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_change

    Command("Cmd_party_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7b01
    set_current_function("party_is_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_join

    Command("Cmd_party_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7b18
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
#original file addr: 0x7b33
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
#original file addr: 0x7b6c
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
#original file addr: 0x7ba0
    set_current_function("camera_keyframe_set")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_keyframe_set

    Command("Cmd_camera_27", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bb6
    set_current_function("camera_keyframe_start")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_keyframe_start

    Command("Cmd_camera_28", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bcc
    set_current_function("btl_monster_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_create

    Command("Cmd_btl_11", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7be8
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
#original file addr: 0x7c08
    set_current_function("btl_is_battle")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_is_battle

    Command("Cmd_btl_20", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7c1a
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
#original file addr: 0x7c44
    set_current_function("TALK_END")
    add_struct(
	id = 96,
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
#original file addr: 0x7c8d
    set_current_function("LP_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventBegin', UNDEF(0x0)],
    )

#Instructions LP_BEGIN

    CallFunctionFromAnotherScript("system", "OnGeneralEventBegin", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ca5
    set_current_function("LP_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventEnd', UNDEF(0x0)],
    )

#Instructions LP_END

    CallFunctionFromAnotherScript("system", "OnGeneralEventEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7cbd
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
#original file addr: 0x7cdc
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
#original file addr: 0x7d03
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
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
#original file addr: 0x7d64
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
#original file addr: 0x7d7c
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
#original file addr: 0x7da0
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
#original file addr: 0x7da9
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
#original file addr: 0x7db6
    set_current_function("event_reset_allskip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

#Instructions event_reset_allskip

    Command("Cmd_event_1B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7dc3
    set_current_function("event_set_no_del_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_set_no_del_chr

    Command("Cmd_event_1C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7dd9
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
#original file addr: 0x7df9
    set_current_function("event_load_anime_clip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

#Instructions event_load_anime_clip

    Command("Cmd_event_1E", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e06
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
#original file addr: 0x7e21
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
#original file addr: 0x7e2e
    set_current_function("mes_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_coordinate

    Command("Cmd_text_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e53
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
#original file addr: 0x7e78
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
#original file addr: 0x7e98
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
#original file addr: 0x7ec2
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
#original file addr: 0x7ed8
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
#original file addr: 0x7eea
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
#original file addr: 0x7efc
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
#original file addr: 0x7f21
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
#original file addr: 0x7f41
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
#original file addr: 0x7f70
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
#original file addr: 0x7fb8
    set_current_function("effect_set_transform_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform_chr

    Command("Cmd_unknown_5_05", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x800f
    set_current_function("sound_play_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_bgm

    Command("Cmd_sound_1D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x803e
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
#original file addr: 0x8059
    set_current_function("ui_chr_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_chr_name_visual

    Command("Cmd_ui_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8083
    set_current_function("ui_name_visual_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_name_visual_wait

    Command("Cmd_ui_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8099
    set_current_function("ui_map_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_map_name_visual

    Command("Cmd_ui_02", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x80be
    set_current_function("Init")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'テスト用', UNDEF(0x0), 'chr5123', UNDEF(0x0), 'a1027.TK_TEST', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(11), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(11), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(11), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'map.SetLeader', UNDEF(0x0), 'リーダー切り替え', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = ['t_npc_a1027', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1027', UNDEF(0x0)],
    )

#Instructions Init

    AssignVar("VAR_0", '前川部屋です')
    POP2(1)
    CallFunction("CreateChara", [INT(182), INT(0), INT(0), INT(2), 'テスト用', 'chr5123', 'a1027.TK_TEST'])
    CallFunction("chr_status_set", [INT(65000), INT(0), INT(5)])
    CallFunction("chr_status_set", [INT(65000), INT(4), INT(0)])
    CallFunction("chr_status_set", [INT(65001), INT(0), INT(5)])
    CallFunction("chr_status_set", [INT(65001), INT(4), INT(0)])
    CallFunction("chr_status_set", [INT(65002), INT(0), INT(5)])
    CallFunction("chr_status_set", [INT(65002), INT(4), INT(0)])
    CallFunction("chr_status_set", [INT(65000), INT(11), INT(30)])
    CallFunction("chr_status_set", [INT(65001), INT(11), INT(30)])
    CallFunction("chr_status_set", [INT(65002), INT(11), INT(30)])
    CallFunction("chr_set_check_function", [INT(182), 'map.SetLeader', 'リーダー切り替え'])
    CallFunction("chr_set_pos", [INT(65533), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("map_load_npc_table", ['t_npc_a1027'])
    CallFunction("map_load_mons_table", ['t_mon_a1027'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82a9
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), 'door03', UNDEF(0x0), 'door.AniDoorWait1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), 'door02', UNDEF(0x0), 'door.AniDoorWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    Command("Cmd_map_14", ['door03', 'door.AniDoorWait1'])
    Command("Cmd_map_14", ['door02', 'door.AniDoorWait2'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82e5
    set_current_function("SetLeader")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#B_0#M_4>', UNDEF(0x0), '<K>Do you want to switch leaders?', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SetLeader

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(182), '<#E_0#B_0#M_4>', '<K>Quer trocar de líder?'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x833f
    set_current_function("CreateChara")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(131072), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(131072), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CreateChara

    CallFunction("chr_create", [LoadVar("PARAM_6"), LoadVar("PARAM_1"), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_6"), INT(131072)])
    CallFunction("chr_set_display_name", [LoadVar("PARAM_6"), LoadVar("PARAM_2")])
    CallFunction("chr_set_pos", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), INT(180)])
    CallFunction("chr_set_talk_event", [LoadVar("PARAM_6"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x83e4
    set_current_function("TK_EventTest")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_EventTest

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8426
    set_current_function("TK_EventTest1")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Event Next: Same map', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Event Next: Another map', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Character creation in event: delete after event', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Character creation in the event: not deleted after the event', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'In-event character creation: Boss battle + subsequent events', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effect activation in the event', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'MAYA Events', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cut_scene event', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Choice display at end', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Events with no players', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Automatic loading of animation clips', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Switch parties at the event end', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Put out a monster to confirm event hooking during the battle.', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'name direction', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9001), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9002), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9008), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9005), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9010), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9003), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9011), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9012), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), 'mon9999', UNDEF(0x0), 'MonsterArea1', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(60000), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9014), UNDEF(0x0)],
    )

#Instructions TK_EventTest1

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(10), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Próx Evento: Mesmo mapa', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Próx Evento: Outro mapa', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Criação de personagem no evento: deletar após o evento', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Criação de personagem no evento: não deletado após o evento', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Criação de personagem no evento: Batalha de chefe + eventos subsequentes', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Ativação de efeito no evento', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Eventos da MAYA', INT(6)])
    CallFunction("menu_additem", [INT(0), 'cut_scene event', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Exibição de escolha no fim', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Eventos sem jogadores', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Carregamento automático de clipes de animação', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Trocar grupos no fim do evento', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Colocar um monstro para confirmar o gancho do evento durante a batalha.', INT(12)])
    CallFunction("menu_additem", [INT(0), 'direção do nome', INT(13)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_close", [INT(0)])
    CallFunction("TALK_END", [])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_2", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_3", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_3", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_3", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_4", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_5", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_6", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_6", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_7", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_8", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_9", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_9", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_10", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_11", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_12", equal(LoadResult(0), INT(13)))
    JUMP('Loc_2')

    Label("Loc_3")

    CallFunction("EVENT_NEXT", [INT(9001), INT(0)])
    JUMP('Loc_2')

    Label("Loc_4")

    CallFunction("EVENT_NEXT", [INT(9002), INT(0)])
    JUMP('Loc_2')

    Label("Loc_5")

    CallFunction("EVENT_NEXT", [INT(9008), INT(0)])
    JUMP('Loc_2')

    Label("Loc_6")

    CallFunction("EVENT_NEXT", [INT(9005), INT(0)])
    JUMP('Loc_2')

    Label("Loc_7")

    CallFunction("EVENT_NEXT", [INT(9010), INT(0)])
    JUMP('Loc_2')

    Label("Loc_8")

    CallFunction("EVENT_NEXT", [INT(9003), INT(0)])
    JUMP('Loc_2')

    Label("Loc_9")

    CallFunction("EVENT_NEXT", [INT(9011), INT(0)])
    JUMP('Loc_2')

    Label("Loc_10")

    CallFunction("EVENT_NEXT", [INT(9012), INT(0)])
    JUMP('Loc_2')

    Label("Loc_11")

    CallFunction("btl_monster_create", [INT(65535), 'mon9999', 'MonsterArea1'])
    CallFunction("chr_set_pos", [INT(60000), FLOAT(-5.0), FLOAT(0.0), FLOAT(5.0), INT(180)])
    JUMP('Loc_2')

    Label("Loc_12")

    CallFunction("EVENT_NEXT", [INT(9014), INT(0)])
    JUMP('Loc_2')

    Label("Loc_2")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x8929
    set_current_function("TK_EventTest2")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'PA', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '?!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '…', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '?', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Sweat', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '... loop', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_EventTest2

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_08", [INT(65535), 'PA'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_PA", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(65534)])
    Command("Cmd_text_08", [INT(65535), '?!'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_BIKHATE", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(65534)])
    Command("Cmd_text_08", [INT(65535), '…'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_TEN", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(65534)])
    Command("Cmd_text_08", [INT(65535), '!'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_BIKKURI", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(65534)])
    Command("Cmd_text_08", [INT(65535), '?'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_HATENA", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(65534)])
    Command("Cmd_text_08", [INT(65535), 'Suor'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_HIYAASE", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(65534)])
    Command("Cmd_text_08", [INT(65535), '... loop'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_TEN_LOOP", [INT(65534), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(8.0)])
    CallFunction("EMO_STOP", [INT(65534)])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c35
    set_current_function("TK_EventTest3")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_EventTest3

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c68
    set_current_function("TK_EventTest4")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_EventTest4

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c9b
    set_current_function("EventTest1000")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions EventTest1000

    CallFunction("reset_flag", [INT(300)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8cb9
    set_current_function("EventTest1001")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9002), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(5.549999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.040998458862305), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(6.296998977661133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.636999130249023), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(6.548999786376953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.464999198913574), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.730998992919922), UNDEF(0x0), FLOAT(4.309999465942383), UNDEF(0x0), FLOAT(6.71299934387207), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(89.86199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(4.168998718261719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.040998458862305), UNDEF(0x0), FLOAT(270.50390625), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(-4.803998947143555), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.810998916625977), UNDEF(0x0), FLOAT(280.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(-4.803998947143555), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.810999870300293), UNDEF(0x0), FLOAT(258.8280029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1001

    CallFunction("EVENT_BEGIN", [INT(9002)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("sound_stop_bgm", [FLOAT(0.0), INT(0)])
    CallFunction("event_entry_chr", [INT(65000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65001), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65002), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65000), FLOAT(5.549999237060547), FLOAT(0.0), FLOAT(5.040998458862305), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65001), FLOAT(6.296998977661133), FLOAT(0.0), FLOAT(6.636999130249023), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65002), FLOAT(6.548999786376953), FLOAT(0.0), FLOAT(3.464999198913574), FLOAT(270.0)])
    CallFunction("chr_reset_flag", [INT(65050), INT(256)])
    CallFunction("chr_reset_flag", [INT(65051), INT(256)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.730998992919922), FLOAT(4.309999465942383), FLOAT(6.71299934387207), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.8299999237060547), FLOAT(89.86199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1999998092651367), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65000), FLOAT(4.168998718261719), FLOAT(0.0), FLOAT(5.040998458862305), FLOAT(270.50390625)])
    CallFunction("chr_set_pos", [INT(65001), FLOAT(-4.803998947143555), FLOAT(0.0), FLOAT(6.810998916625977), FLOAT(280.5009765625)])
    CallFunction("chr_set_pos", [INT(65002), FLOAT(-4.803998947143555), FLOAT(0.0), FLOAT(3.810999870300293), FLOAT(258.8280029296875)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x906d
    set_current_function("EventTest1001_END")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1001_END

    CallFunction("chr_set_flag", [INT(65050), INT(256)])
    CallFunction("chr_set_flag", [INT(65051), INT(256)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x90c7
    set_current_function("EventTest1002")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9003), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = ['maya_scene_test0', UNDEF(0x0), 'test0', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['camera', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), 'locator1', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = ['test0', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1002

    CallFunction("EVENT_BEGIN", [INT(9003)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65001), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65002), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(65000), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['maya_scene_test0', 'test0', INT(0)])
    CallFunction("event_maya_scene_attach_camera", ['camera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(65000), 'locator1', INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['test0', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9315
    set_current_function("EventTest1002_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1002_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(30.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x935a
    set_current_function("EventTest1004")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9005), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(5.549999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.040998458862305), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(6.296998977661133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.636999130249023), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(6.548999786376953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.464999198913574), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9919998645782471), UNDEF(0x0), FLOAT(2.7529993057250977), UNDEF(0x0), FLOAT(5.07499885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.369999885559082), UNDEF(0x0), FLOAT(86.86199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.720996856689453), UNDEF(0x0), FLOAT(3.1229991912841797), UNDEF(0x0), FLOAT(5.106998443603516), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.769998550415039), UNDEF(0x0), FLOAT(90.6619873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAkubi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvEnzetu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGourei', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(5208), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), 'door00', UNDEF(0x0), 'door.AniDoorOpen1', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1004

    CallFunction("EVENT_BEGIN", [INT(9005)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65001), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_set_no_del_chr", [INT(2)])
    CallFunction("chr_set_pos", [INT(65000), FLOAT(5.549999237060547), FLOAT(0.0), FLOAT(5.040998458862305), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65001), FLOAT(6.296998977661133), FLOAT(0.0), FLOAT(6.636999130249023), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65002), FLOAT(6.548999786376953), FLOAT(0.0), FLOAT(3.464999198913574), FLOAT(270.0)])
    CallFunction("chr_reset_flag", [INT(65050), INT(256)])
    CallFunction("chr_reset_flag", [INT(65051), INT(256)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9919998645782471), FLOAT(2.7529993057250977), FLOAT(5.07499885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.369999885559082), FLOAT(86.86199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat", [FLOAT(-11.720996856689453), FLOAT(3.1229991912841797), FLOAT(5.106998443603516), LoadVar("VAR_0"), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.769998550415039), FLOAT(90.6619873046875), FLOAT(-0.0), LoadVar("VAR_0"), INT(3), INT(-1)])
    Command("SetAnimation", [INT(65000), INT(2), 'AniEvAkubi'])
    Command("SetAnimation", [INT(65001), INT(2), 'AniEvEnzetu'])
    Command("SetAnimation", [INT(65002), INT(2), 'AniEvGakkari'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGourei'])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_bgm", [INT(5208), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    Command("Cmd_map_14", ['door00', 'door.AniDoorOpen1'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x97e8
    set_current_function("EventTest1004_END")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1004_END

    CallFunction("chr_set_flag", [INT(65050), INT(256)])
    CallFunction("chr_set_flag", [INT(65051), INT(256)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9836
    set_current_function("EventTest1006")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9008), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(5.549999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.040998458862305), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(6.296998977661133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.636999130249023), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(6.548999786376953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.464999198913574), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9919998645782471), UNDEF(0x0), FLOAT(2.7529993057250977), UNDEF(0x0), FLOAT(5.07499885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.369999885559082), UNDEF(0x0), FLOAT(86.86199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.720996856689453), UNDEF(0x0), FLOAT(3.1229991912841797), UNDEF(0x0), FLOAT(5.106998443603516), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.769998550415039), UNDEF(0x0), FLOAT(90.6619873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAkubi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvEnzetu', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGakkari', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGourei', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(5208), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), 'door00', UNDEF(0x0), 'door.AniDoorOpen1', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1006

    CallFunction("EVENT_BEGIN", [INT(9008)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65001), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65000), FLOAT(5.549999237060547), FLOAT(0.0), FLOAT(5.040998458862305), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65001), FLOAT(6.296998977661133), FLOAT(0.0), FLOAT(6.636999130249023), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65002), FLOAT(6.548999786376953), FLOAT(0.0), FLOAT(3.464999198913574), FLOAT(270.0)])
    CallFunction("chr_reset_flag", [INT(65050), INT(256)])
    CallFunction("chr_reset_flag", [INT(65051), INT(256)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9919998645782471), FLOAT(2.7529993057250977), FLOAT(5.07499885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.369999885559082), FLOAT(86.86199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat", [FLOAT(-11.720996856689453), FLOAT(3.1229991912841797), FLOAT(5.106998443603516), LoadVar("VAR_0"), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.769998550415039), FLOAT(90.6619873046875), FLOAT(-0.0), LoadVar("VAR_0"), INT(3), INT(-1)])
    Command("SetAnimation", [INT(65000), INT(2), 'AniEvAkubi'])
    Command("SetAnimation", [INT(65001), INT(2), 'AniEvEnzetu'])
    Command("SetAnimation", [INT(65002), INT(2), 'AniEvGakkari'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGourei'])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_bgm", [INT(5208), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    Command("Cmd_map_14", ['door00', 'door.AniDoorOpen1'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x9caf
    set_current_function("EventTest1006_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1006_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(5.0), FLOAT(0.0), FLOAT(-5.0), FLOAT(0.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9cf4
    set_current_function("EventTest1008")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9010), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), 'mon1000', UNDEF(0x0), 'BOSS_Test_Area', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evmon1000_00', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/evmon1000_01', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(35.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(35.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3919992446899414), UNDEF(0x0), FLOAT(3.322999954223633), UNDEF(0x0), FLOAT(29.61199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.442996978759766), UNDEF(0x0), FLOAT(24.211997985839844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.303999900817871), UNDEF(0x0), FLOAT(3.322999954223633), UNDEF(0x0), FLOAT(39.23199462890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.442996978759766), UNDEF(0x0), FLOAT(24.211997985839844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(55.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1075), UNDEF(0x0), INT(65535), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-243.97296142578125), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(-172.87396240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(5208), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.17899996042251587), UNDEF(0x0), FLOAT(3.0229997634887695), UNDEF(0x0), FLOAT(44.57398986816406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.741998672485352), UNDEF(0x0), FLOAT(-2.3859996795654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64980), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBark', UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(64980), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Head', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1042), UNDEF(0x0), INT(64980), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1008

    CallFunction("EVENT_BEGIN", [INT(9010)])
    CallFunction("btl_monster_create", [INT(64980), 'mon1000', 'BOSS_Test_Area'])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evmon1000_00', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/evmon1000_01', INT(0)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65001), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(64980), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65000), FLOAT(-5.0), FLOAT(0.0), FLOAT(35.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(65001), FLOAT(-0.0), FLOAT(0.0), FLOAT(40.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(65002), FLOAT(5.0), FLOAT(0.0), FLOAT(35.0), FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(65050), INT(256)])
    CallFunction("chr_reset_flag", [INT(65051), INT(256)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.3919992446899414), FLOAT(3.322999954223633), FLOAT(29.61199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.442996978759766), FLOAT(24.211997985839844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat", [FLOAT(-2.303999900817871), FLOAT(3.322999954223633), FLOAT(39.23199462890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.442996978759766), FLOAT(24.211997985839844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(64980), FLOAT(0.0), FLOAT(0.0), FLOAT(55.0), INT(180)])
    CallFunction("chr_set_alpha", [INT(64980), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("chr_move_forward", [INT(65000), FLOAT(8.0), FLOAT(6.0), INT(3), INT(1)])
    CallFunction("chr_move_forward", [INT(65001), FLOAT(8.0), FLOAT(6.0), INT(3), INT(1)])
    CallFunction("chr_move_forward", [INT(65002), FLOAT(8.0), FLOAT(6.0), INT(3), INT(1)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(500), INT(0), INT(0), INT(55), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("sound_play_se3D", [INT(1075), INT(65535), FLOAT(1.0), INT(0), INT(0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(-243.97296142578125), FLOAT(1.0099997520446777), FLOAT(-172.87396240234375), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_set_alpha", [INT(64980), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_move_to", [INT(64980), FLOAT(0.0), FLOAT(0.0), FLOAT(52.0), INT(3), INT(1), INT(1)])
    CallFunction("chr_wait_move", [INT(64980)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_bgm", [INT(5208), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.17899996042251587), FLOAT(3.0229997634887695), FLOAT(44.57398986816406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.741998672485352), FLOAT(-2.3859996795654297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1999998092651367), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(64980), INT(16)])
    Command("SetAnimation", [INT(64980), INT(2), 'AniEvBark'])
    CallFunction("wait_f", [INT(20)])
    CallFunction("effect_play", [INT(65535), INT(3002), INT(501), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(501), INT(64980), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Head', INT(3)])
    CallFunction("sound_play_se3D", [INT(1042), INT(64980), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), '', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_f", [INT(50)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xa5b3
    set_current_function("EventTest1008_END")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64980), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(5030), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(5031), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(64980), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['BOSS_Test_Area', UNDEF(0x0)],
    )

#Instructions EventTest1008_END

    CallFunction("chr_reset_flag", [INT(64980), INT(16)])
    Command("SetAnimation", [INT(64980), INT(2), 'AniWait'])
    CallFunction("effect_release", [INT(64980), INT(5030), INT(0)])
    CallFunction("effect_release", [INT(64980), INT(5031), INT(0)])
    CallFunction("chr_reset_flag", [INT(64980), INT(2)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(45.0), FLOAT(0.0)])
    CallFunction("set_flag", [INT(7)])
    CallFunction("EVENT_END_BTL", ['BOSS_Test_Area', '', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa6b5
    set_current_function("EventTest1005")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9007), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(-222.54998779296875), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(-173.04095458984375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(-221.2969970703125), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(-174.636962890625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(-221.5489501953125), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(-171.4649658203125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-222.99200439453125), UNDEF(0x0), FLOAT(2.7529993057250977), UNDEF(0x0), FLOAT(-173.074951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.369999885559082), UNDEF(0x0), FLOAT(86.86199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-238.720947265625), UNDEF(0x0), FLOAT(3.1229991912841797), UNDEF(0x0), FLOAT(-173.10699462890625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.769998550415039), UNDEF(0x0), FLOAT(90.6619873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(5208), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1005

    CallFunction("EVENT_BEGIN", [INT(9007)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [INT(65000), FLOAT(-222.54998779296875), FLOAT(1.0099997520446777), FLOAT(-173.04095458984375), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65001), FLOAT(-221.2969970703125), FLOAT(1.0099997520446777), FLOAT(-174.636962890625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65002), FLOAT(-221.5489501953125), FLOAT(1.0099997520446777), FLOAT(-171.4649658203125), FLOAT(270.0)])
    CallFunction("chr_reset_flag", [INT(65050), INT(256)])
    CallFunction("chr_reset_flag", [INT(65051), INT(256)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-222.99200439453125), FLOAT(2.7529993057250977), FLOAT(-173.074951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.369999885559082), FLOAT(86.86199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_lookat", [FLOAT(-238.720947265625), FLOAT(3.1229991912841797), FLOAT(-173.10699462890625), LoadVar("VAR_0"), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.769998550415039), FLOAT(90.6619873046875), FLOAT(-0.0), LoadVar("VAR_0"), INT(3), INT(-1)])
    CallFunction("chr_move_forward", [INT(65000), FLOAT(8.0), FLOAT(6.0), INT(3), INT(1)])
    CallFunction("chr_move_forward", [INT(65001), FLOAT(8.0), FLOAT(6.0), INT(3), INT(1)])
    CallFunction("chr_move_forward", [INT(65002), FLOAT(8.0), FLOAT(6.0), INT(3), INT(1)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_bgm", [INT(5208), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xaa89
    set_current_function("EventTest1005_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1005_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaace
    set_current_function("EventTest1009")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9011), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7239999771118164), UNDEF(0x0), FLOAT(2.6999998092651367), UNDEF(0x0), FLOAT(-2.358999252319336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.36199951171875), UNDEF(0x0), FLOAT(-16.511993408203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1009

    CallFunction("EVENT_BEGIN", [INT(9011)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.7239999771118164), FLOAT(2.6999998092651367), FLOAT(-2.358999252319336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.36199951171875), FLOAT(-16.511993408203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xac51
    set_current_function("EventTest1009_END")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Advance to the next event', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Advance to another map event', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "It's over.", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(9004), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1009_END

    CallFunction("event_reset_allskip", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("party_is_join", [INT(63), INT(-1)])
    JumpWhenFalse("Loc_13", LoadResult(0))
    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(2), INT(-1), INT(0)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_join", [INT(1), INT(-1), INT(0)])
    CallFunction("party_join", [INT(3), INT(-1), INT(0)])
    CallFunction("party_set_leader", [INT(0), INT(-1)])
    CallFunction("party_change", [INT(0)])
    JUMP('Loc_14')

    Label("Loc_13")

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(63), INT(-1), INT(0)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_join", [INT(1), INT(-1), INT(0)])
    CallFunction("party_join", [INT(3), INT(-1), INT(0)])
    CallFunction("party_set_leader", [INT(63), INT(-1)])
    CallFunction("party_change", [INT(0)])

    Label("Loc_14")

    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Avançar para o próximo evento', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Avançar para evento em outro mapa', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Acabou.', INT(2)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(0), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_15", LoadResult(0))
    AssignVar("VAR_1", 'キャンセルされた')
    POP2(1)
    JUMP('Loc_16')

    Label("Loc_15")

    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_17", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_18", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_19", equal(LoadResult(0), INT(2)))
    JUMP('Loc_16')

    Label("Loc_17")

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    JUMP('Loc_16')

    Label("Loc_18")

    CallFunction("EVENT_NEXT", [INT(9004), INT(0)])
    JUMP('Loc_16')

    Label("Loc_19")

    CallFunction("EVENT_END", [])
    JUMP('Loc_16')

    Label("Loc_16")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xaff2
    set_current_function("EventTest1010")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9012), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['sample0', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1010

    CallFunction("EVENT_BEGIN", [INT(9012)])
    CallFunction("event_cutscene_load", ['sample0'])
    CallFunction("event_cutscene_setup", [])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_cutscene_play", [])
    CallFunction("event_cutscene_wait", [])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb0ac
    set_current_function("EventTest1010_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1010_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb0f1
    set_current_function("CutsceneFunc0")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), 'Hello', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), 'This is a test.', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CutsceneFunc0

    Command("Cmd_text_00", [INT(0), 'Olá'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(0), 'Isto é um teste.'])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb13c
    set_current_function("CutsceneFunc1")
#Instructions CutsceneFunc1

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb145
    set_current_function("EventTest1011")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9014), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(270.0198974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.12299999594688416), UNDEF(0x0), FLOAT(1.5479998588562012), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(4.799999237060547), UNDEF(0x0), FLOAT(154.3800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.310999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2609996795654297), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'pvis_c0010', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'pvis_c0010', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'cvis1_c0000', UNDEF(0x0), INT(300), UNDEF(0x0), INT(380), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'cvis1_c0000_1', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1011

    CallFunction("EVENT_BEGIN", [INT(9014)])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(270.0198974609375)])
    CallFunction("chr_set_alpha", [INT(0), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(0), '', FLOAT(0.12299999594688416), FLOAT(1.5479998588562012), FLOAT(0.09599998593330383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(0), FLOAT(4.799999237060547), FLOAT(154.3800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.310999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("camera_distance", [FLOAT(1.2609996795654297), INT(3), INT(3), INT(-1)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("ui_map_name_visual", [INT(0), 'pvis_c0010', INT(840), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("ui_map_name_visual", [INT(1), 'pvis_c0010', INT(1), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(1)])
    CallFunction("ui_chr_name_visual", [INT(3), 'cvis1_c0000', INT(300), INT(380), INT(1)])
    CallFunction("wait", [FLOAT(3.799999237060547)])
    CallFunction("ui_chr_name_visual", [INT(4), 'cvis1_c0000_1', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(4)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xb485
    set_current_function("EventTest1011_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTest1011_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb4ca
    set_current_function("EventTalk1000")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(9006), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8439998626708984), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0), FLOAT(1.6929998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(131.656005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.428998947143555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTalk1000

    CallFunction("EVENT_BEGIN", [INT(9006)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_load_anime_clip", [])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65001), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65002), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(65050), INT(256)])
    CallFunction("chr_reset_flag", [INT(65051), INT(256)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8439998626708984), FLOAT(1.2319998741149902), FLOAT(1.6929998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.786998748779297), FLOAT(131.656005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.428998947143555), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb719
    set_current_function("EventTalk1000_END")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTalk1000_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(65050), INT(256)])
    CallFunction("chr_set_flag", [INT(65051), INT(256)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb794
    set_current_function("EventTestLP00")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(253.489990234375), UNDEF(0x0), FLOAT(82.44998168945312), UNDEF(0x0), FLOAT(-58.44999694824219), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(78.0), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.54999542236328), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(253.489990234375), UNDEF(0x0), FLOAT(82.44998168945312), UNDEF(0x0), FLOAT(-58.44999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(78.0), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.54999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1700000762939453), UNDEF(0x0), FLOAT(64.72000122070312), UNDEF(0x0), FLOAT(-99.94000244140625), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(78.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.54999542236328), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-94.00997924804688), UNDEF(0x0), FLOAT(63.239990234375), UNDEF(0x0), FLOAT(-144.47998046875), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(51.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.54999542236328), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-196.739990234375), UNDEF(0x0), FLOAT(63.13999938964844), UNDEF(0x0), FLOAT(-153.25), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.54999542236328), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Key camera used in creation', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-113.26998901367188), UNDEF(0x0), FLOAT(59.989990234375), UNDEF(0x0), FLOAT(-102.26998901367188), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(348.0), UNDEF(0x0), FLOAT(298.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4599999189376831), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-113.26998901367188), UNDEF(0x0), FLOAT(59.989990234375), UNDEF(0x0), FLOAT(-102.26998901367188), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(344.0), UNDEF(0x0), FLOAT(87.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4599999189376831), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTestLP00

    CallFunction("EVENT_BEGIN", [INT(0)])
    CallFunction("mes_coordinate", [INT(100), INT(100), INT(-1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(253.489990234375), FLOAT(82.44998168945312), FLOAT(-58.44999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.0), FLOAT(78.0), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(29.54999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    CallFunction("camera_lookat", [FLOAT(253.489990234375), FLOAT(82.44998168945312), FLOAT(-58.44999694824219), INT(0), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.0), FLOAT(78.0), FLOAT(-4.0), INT(0), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(29.54999542236328), INT(0), INT(7), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), INT(0), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.1700000762939453), FLOAT(64.72000122070312), FLOAT(-99.94000244140625), FLOAT(3.5), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.0), FLOAT(78.0), FLOAT(0.0), FLOAT(3.5), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(29.54999542236328), FLOAT(3.5), INT(7), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), FLOAT(3.5), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-94.00997924804688), FLOAT(63.239990234375), FLOAT(-144.47998046875), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.0), FLOAT(51.0), FLOAT(0.0), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(29.54999542236328), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-196.739990234375), FLOAT(63.13999938964844), FLOAT(-153.25), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.0), FLOAT(90.0), FLOAT(8.0), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(29.54999542236328), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), FLOAT(1.299999713897705), INT(7), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    Command("Cmd_text_08", [INT(65535), 'Câmera chave usada na criação'])
    CallFunction("wait", [FLOAT(3.5)])
    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    CallFunction("camera_lookat", [FLOAT(-113.26998901367188), FLOAT(59.989990234375), FLOAT(-102.26998901367188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(348.0), FLOAT(298.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4599999189376831), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-113.26998901367188), FLOAT(59.989990234375), FLOAT(-102.26998901367188), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(344.0), FLOAT(87.0), FLOAT(0.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4599999189376831), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbdf7
    set_current_function("EventTestLP00_END")
    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'LP test event activation', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EventTestLP00_END

    CallFunction("LP_BEGIN", [])
    Command("Cmd_text_08", [INT(65535), 'ativação de evento de teste LP'])
    CallFunction("wait_prompt", [])
    CallFunction("reset_flag", [INT(300)])
    CallFunction("LP_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe54
    set_current_function("LookPointTest00")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(100), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.333000183105469), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(4.503999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.419998168945312), UNDEF(0x0), FLOAT(-47.49800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9860000610351562), UNDEF(0x0), FLOAT(4.142000198364258), UNDEF(0x0), FLOAT(12.981998443603516), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.6199951171875), UNDEF(0x0), FLOAT(-154.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.663999557495117), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(4.604999542236328), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.81999969482422), UNDEF(0x0), FLOAT(24.501998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.604000091552734), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(11.168998718261719), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.219993591308594), UNDEF(0x0), FLOAT(132.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Splincke camera', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.333000183105469), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(4.503999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.419998168945312), UNDEF(0x0), FLOAT(-47.49800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9860000610351562), UNDEF(0x0), FLOAT(4.142000198364258), UNDEF(0x0), FLOAT(12.981998443603516), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.6199951171875), UNDEF(0x0), FLOAT(-154.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.663999557495117), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(4.604999542236328), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.81999969482422), UNDEF(0x0), FLOAT(24.501998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.604000091552734), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(11.168998718261719), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.219993591308594), UNDEF(0x0), FLOAT(132.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Hermite key camera', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.333000183105469), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(4.503999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.419998168945312), UNDEF(0x0), FLOAT(-47.49800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9860000610351562), UNDEF(0x0), FLOAT(4.142000198364258), UNDEF(0x0), FLOAT(12.981998443603516), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.6199951171875), UNDEF(0x0), FLOAT(-154.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.663999557495117), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(4.604999542236328), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.81999969482422), UNDEF(0x0), FLOAT(24.501998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.604000091552734), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(11.168998718261719), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.219993591308594), UNDEF(0x0), FLOAT(132.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'cosine key camera', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'cosine camera', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.333000183105469), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(4.503999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.419998168945312), UNDEF(0x0), FLOAT(-47.49800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9860000610351562), UNDEF(0x0), FLOAT(4.142000198364258), UNDEF(0x0), FLOAT(12.981998443603516), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.6199951171875), UNDEF(0x0), FLOAT(-154.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.663999557495117), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(4.604999542236328), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.81999969482422), UNDEF(0x0), FLOAT(24.501998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.604000091552734), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(11.168998718261719), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.219993591308594), UNDEF(0x0), FLOAT(132.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.333000183105469), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(4.503999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.419998168945312), UNDEF(0x0), FLOAT(-47.49800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9860000610351562), UNDEF(0x0), FLOAT(4.142000198364258), UNDEF(0x0), FLOAT(12.981998443603516), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.6199951171875), UNDEF(0x0), FLOAT(-154.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.663999557495117), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(4.604999542236328), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.81999969482422), UNDEF(0x0), FLOAT(24.501998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.604000091552734), UNDEF(0x0), FLOAT(4.486000061035156), UNDEF(0x0), FLOAT(11.168998718261719), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.219993591308594), UNDEF(0x0), FLOAT(132.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Key camera with Hermite at the beginning and end', UNDEF(0x0), INT(10), UNDEF(0x0), 'and Spline at the rest', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LookPointTest00

    CallFunction("EVENT_BEGIN", [INT(0)])
    CallFunction("mes_coordinate", [INT(100), INT(100), INT(-1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.333000183105469), FLOAT(3.6999998092651367), FLOAT(4.503999710083008), INT(0), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.419998168945312), FLOAT(-47.49800109863281), FLOAT(-0.0), INT(0), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(7), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9860000610351562), FLOAT(4.142000198364258), FLOAT(12.981998443603516), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(33.6199951171875), FLOAT(-154.2979736328125), FLOAT(-0.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.663999557495117), FLOAT(4.486000061035156), FLOAT(4.604999542236328), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.81999969482422), FLOAT(24.501998901367188), FLOAT(-0.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.604000091552734), FLOAT(4.486000061035156), FLOAT(11.168998718261719), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.219993591308594), FLOAT(132.10198974609375), FLOAT(-0.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    Command("Cmd_text_08", [INT(65535), 'câmera Splincke'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.333000183105469), FLOAT(3.6999998092651367), FLOAT(4.503999710083008), INT(0), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.419998168945312), FLOAT(-47.49800109863281), FLOAT(-0.0), INT(0), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(6), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9860000610351562), FLOAT(4.142000198364258), FLOAT(12.981998443603516), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(33.6199951171875), FLOAT(-154.2979736328125), FLOAT(-0.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.663999557495117), FLOAT(4.486000061035156), FLOAT(4.604999542236328), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.81999969482422), FLOAT(24.501998901367188), FLOAT(-0.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.604000091552734), FLOAT(4.486000061035156), FLOAT(11.168998718261719), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.219993591308594), FLOAT(132.10198974609375), FLOAT(-0.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    Command("Cmd_text_08", [INT(65535), 'câmera chave Hermite'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.333000183105469), FLOAT(3.6999998092651367), FLOAT(4.503999710083008), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.419998168945312), FLOAT(-47.49800109863281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9860000610351562), FLOAT(4.142000198364258), FLOAT(12.981998443603516), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(33.6199951171875), FLOAT(-154.2979736328125), FLOAT(-0.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.663999557495117), FLOAT(4.486000061035156), FLOAT(4.604999542236328), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.81999969482422), FLOAT(24.501998901367188), FLOAT(-0.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.604000091552734), FLOAT(4.486000061035156), FLOAT(11.168998718261719), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.219993591308594), FLOAT(132.10198974609375), FLOAT(-0.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    Command("Cmd_text_08", [INT(65535), 'câmera chave cosseno'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), 'câmera cosseno'])
    CallFunction("camera_lookat", [FLOAT(6.333000183105469), FLOAT(3.6999998092651367), FLOAT(4.503999710083008), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.419998168945312), FLOAT(-47.49800109863281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9860000610351562), FLOAT(4.142000198364258), FLOAT(12.981998443603516), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(33.6199951171875), FLOAT(-154.2979736328125), FLOAT(-0.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.663999557495117), FLOAT(4.486000061035156), FLOAT(4.604999542236328), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.81999969482422), FLOAT(24.501998901367188), FLOAT(-0.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.604000091552734), FLOAT(4.486000061035156), FLOAT(11.168998718261719), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.219993591308594), FLOAT(132.10198974609375), FLOAT(-0.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.0), FLOAT(1.799999713897705), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_keyframe_set", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.333000183105469), FLOAT(3.6999998092651367), FLOAT(4.503999710083008), INT(0), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.419998168945312), FLOAT(-47.49800109863281), FLOAT(-0.0), INT(0), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(6), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(6), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.9860000610351562), FLOAT(4.142000198364258), FLOAT(12.981998443603516), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(33.6199951171875), FLOAT(-154.2979736328125), FLOAT(-0.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.663999557495117), FLOAT(4.486000061035156), FLOAT(4.604999542236328), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.81999969482422), FLOAT(24.501998901367188), FLOAT(-0.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0), FLOAT(1.799999713897705), INT(7), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.604000091552734), FLOAT(4.486000061035156), FLOAT(11.168998718261719), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.219993591308594), FLOAT(132.10198974609375), FLOAT(-0.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.0), FLOAT(1.799999713897705), INT(6), INT(-1)])
    CallFunction("camera_keyframe_start", [INT(-1)])
    Command("Cmd_text_08", [INT(65535), 'Câmera chave com Hermite no início e fim', INT(10), 'e Spline no resto'])
    CallFunction("wait_prompt", [])
    CallFunction("set_flag", [INT(300)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcd60
    set_current_function("OnDead")
    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(240), UNDEF(0x0), 'EventTestLP00', UNDEF(0x0)],
    )

#Instructions OnDead

    CallFunction("btl_is_battle", [INT(1)])
    JumpWhenFalse("Loc_20", LoadResult(0))
    CallFunction("event_set_que", [INT(9013), INT(0)])
    JUMP('Loc_21')

    Label("Loc_20")

    Command("Cmd_system_03", [INT(65535), INT(240), 'EventTestLP00'])

    Label("Loc_21")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcdbd
    set_current_function("ST_TEST")
    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions ST_TEST

    CallFunction("set_flag", [INT(300)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcddb
    set_current_function("TK_TEST")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 1', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 2', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 3', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 4', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 5', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 6', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 7', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Test 8', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Get Topic', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_TEST

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    JumpWhenFalse("Loc_22", equal(LoadVar("PARAM_0"), INT(1)))
    Command("Cmd_text_08", [INT(65534), 'Teste 1'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_22")

    JumpWhenFalse("Loc_24", equal(LoadVar("PARAM_0"), INT(2)))
    Command("Cmd_text_08", [INT(65534), 'Teste 2'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("PARAM_0"), INT(3)))
    Command("Cmd_text_08", [INT(65534), 'Teste 3'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("PARAM_0"), INT(4)))
    Command("Cmd_text_08", [INT(65534), 'Teste 4'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("PARAM_0"), INT(5)))
    Command("Cmd_text_08", [INT(65534), 'Teste 5'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("PARAM_0"), INT(6)))
    Command("Cmd_text_08", [INT(65534), 'Teste 6'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("PARAM_0"), INT(7)))
    Command("Cmd_text_08", [INT(65534), 'Teste 7'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("PARAM_0"), INT(8)))
    Command("Cmd_text_08", [INT(65534), 'Teste 8'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_23')

    Label("Loc_30")

    Command("Cmd_text_08", [INT(65534), 'Obter Tópico'])
    CallFunction("wait_prompt", [])

    Label("Loc_23")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()